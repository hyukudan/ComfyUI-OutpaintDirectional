"""
ComfyUI-OutpaintDirectional: Directional Canvas Placement & Outpainting Tools
Copyright (c) 2026 hyukudan
Licensed under the MIT License
"""

from .outpaint_nodes import OutpaintDirectionSelector, OutpaintDirectionalPad

NODE_CLASS_MAPPINGS = {
    "OutpaintDirectionSelector": OutpaintDirectionSelector,
    "PrimitiveCombo": OutpaintDirectionSelector,
    "OutpaintDirectionalPad": OutpaintDirectionalPad,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "OutpaintDirectionSelector": "📐 Outpaint Direction Selector",
    "PrimitiveCombo": "📐 Outpaint Direction Selector (Primitive)",
    "OutpaintDirectionalPad": "📐 Outpaint Directional Canvas Pad",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
