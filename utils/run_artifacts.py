import os
import io
import glob
import time
import shutil
from typing import Optional
from PIL import Image

def _ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)

def _now_stamp() -> str:
    return time.strftime("%Y%m%d-%H%M%S")

def _sorted_image_paths(folder: str) -> list[str]:
    exts = ("*.png", "*.jpg", "*.jpeg", "*.webp")
    imgs = []
    for pattern in exts:
        imgs.extend(glob.glob(os.path.join(folder, pattern)))
        imgs.extend(glob.glob(os.path.join(folder, "**", pattern), recursive=True))
    imgs = sorted(set(imgs), key=lambda p: os.path.getmtime(p))
    return imgs

def save_failure_screenshot(save_dir: str, browser: Optional[object] = None) -> Optional[str]:
    _ensure_dir(save_dir)
    out_path = os.path.join(save_dir, f"failure_screenshot-{_now_stamp()}.png")

    if browser is not None:
        for attr in ("screenshot", "take_screenshot", "save_screenshot"):
            shot = getattr(browser, attr, None)
            if callable(shot):
                try:
                    result = shot(out_path)
                    if isinstance(result, (bytes, bytearray)):
                        with open(out_path, "wb") as f:
                            f.write(result)
                    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
                        return out_path
                except Exception:
                    pass

        try:
            page = getattr(browser, "page", None) or getattr(browser, "current_page", None)
            if page and hasattr(page, "screenshot"):
                data = page.screenshot()  # type: ignore[misc]
                if isinstance(data, (bytes, bytearray)):
                    with open(out_path, "wb") as f:
                        f.write(data)
                    if os.path.getsize(out_path) > 0:
                        return out_path
        except Exception:
            pass
    try:
        imgs = _sorted_image_paths(save_dir)
        if imgs:
            shutil.copy2(imgs[-1], out_path)
            return out_path
    except Exception:
        pass

    return None

def build_run_gif(save_dir: str, gif_name: str = None, duration_ms: int = 600, loop: int = 0) -> Optional[str]:
    _ensure_dir(save_dir)
    imgs = _sorted_image_paths(save_dir)
    if not imgs:
        return None

    frames: list[Image.Image] = []
    for p in imgs:
        try:
            with Image.open(p) as im:
                frames.append(im.convert("RGBA"))
        except Exception:
            continue

    if not frames:
        return None

    if not gif_name:
        gif_name = f"run-{_now_stamp()}.gif"

    gif_path = os.path.join(save_dir, gif_name)

    try:
        frames[0].save(
            gif_path,
            save_all=True,
            append_images=frames[1:],
            duration=duration_ms,
            loop=loop,
            optimize=False,
            disposal=2,
        )
        return gif_path
    except Exception:
        try:
            pal_frames = [frm.convert("P", palette=Image.ADAPTIVE) for frm in frames]
            pal_frames[0].save(
                gif_path,
                save_all=True,
                append_images=pal_frames[1:],
                duration=duration_ms,
                loop=loop,
                optimize=False,
            )
            return gif_path
        except Exception:
            return None