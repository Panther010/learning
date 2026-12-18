import io
from pathlib import Path
import pikepdf
from PIL import Image
from pypdf import PdfReader, PdfWriter


def merge_pdfs(input_files: list[str], output_file: str) -> None:
    """Merge multiple PDFs in order into a single file."""
    writer = PdfWriter()
    for file_path in input_files:
        writer.append(file_path)

    with open(output_file, "wb") as f:
        writer.write(f)


def split_page_range(
    input_file: str,
    start_idx: int,
    end_idx: int,
    output_file: str,
) -> None:
    """
    Extract a slice of pages using 0-based indexing [start_idx:end_idx].
    Example: start_idx=1, end_idx=4 extracts pages 2, 3, and 4 (1-based).
    """
    reader = PdfReader(input_file)
    writer = PdfWriter()

    for page in reader.pages[start_idx:end_idx]:
        writer.add_page(page)

    with open(output_file, "wb") as f:
        writer.write(f)


def split_all_pages(input_file: str, output_dir: str) -> None:
    """Split every page of a PDF into individual files (page_1.pdf, page_2.pdf, ...)."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    reader = PdfReader(input_file)
    for idx, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        with open(out_path / f"page_{idx}.pdf", "wb") as f:
            writer.write(f)


def format_size(num_bytes: int) -> str:
    """Convert bytes to a readable KB/MB string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.2f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"

def format_size(num_bytes: int) -> str:
    """Convert bytes to a readable KB/MB string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.2f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _compress_once(
    input_path: Path,
    output_path: Path,
    max_dimension: int,
    jpeg_quality: int,
) -> int:
    """Resize/re-encode embedded images and return resulting file size in bytes."""
    writer = PdfWriter(clone_from=str(input_path))

    for page in writer.pages:
        for img in page.images:
            pil_img = Image.open(io.BytesIO(img.data))

            # Convert palette/RGBA images to RGB before JPEG re-encoding
            if pil_img.mode in ("RGBA", "LA", "P"):
                pil_img = pil_img.convert("RGB")
            elif pil_img.mode != "RGB":
                pil_img = pil_img.convert("RGB")

            # Downsample large scans/photos while preserving aspect ratio
            if max(pil_img.size) > max_dimension:
                pil_img.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)

            buf = io.BytesIO()
            pil_img.save(buf, format="JPEG", quality=jpeg_quality, optimize=True)
            img.replace(Image.open(io.BytesIO(buf.getvalue())), quality=jpeg_quality)

        page.compress_content_streams(level=9)

    writer.compress_identical_objects(
        remove_duplicates=True,
        remove_unreferenced=True,
    )

    with open(output_path, "wb") as f:
        writer.write(f)

    return output_path.stat().st_size


def compress_pdf_under_limit(
    input_file: str,
    output_file: str,
    target_mb: float = 2.0,
) -> None:
    """Compress a PDF and try progressive settings until under target_mb."""
    input_path = Path(input_file)
    output_path = Path(output_file)
    target_bytes = int(target_mb * 1024 * 1024)

    size_before = input_path.stat().st_size

    # Progressive presets from clearer/larger to smaller/more compressed
    presets = [
        (1800, 75),
        (1500, 65),
        (1250, 55),
        (1000, 45),
    ]

    size_after = size_before
    for max_dim, quality in presets:
        size_after = _compress_once(input_path, output_path, max_dim, quality)
        if size_after <= target_bytes:
            break

    saved = size_before - size_after
    pct = (saved / size_before * 100) if size_before > 0 else 0.0

    print(f"Before: {format_size(size_before)}")
    print(f"After:  {format_size(size_after)}")
    print(f"Saved:  {format_size(saved)} ({pct:.1f}% reduction)")

    if size_after > target_bytes:
        print(f"Warning: Still above {target_mb:.2f} MB. Consider splitting pages or using Ghostscript.")


if __name__ == "__main__":

    # 1. Merge
    # merge_pdfs(["new_passport_part1.pdf", "new_passport_part2.pdf"], "new_passport_full.pdf")

    # 2. Split pages 2-4 (0-indexed: 1 to 4)
    # split_page_range("/Users/bakulseth/PycharmProjects/learning/data/raw/IMG_20261208_0002.pdf", start_idx=7, end_idx=35, output_file="new_passport_part2.pdf")

    # 3. Split all pages into a folder
    # split_all_pages("input.pdf", output_dir="split_pages")

    # 4. Compress
    compress_pdf_under_limit(
        "new_passport_full.pdf",
        "new_compressed_passport.pdf",
        target_mb=5.0)
