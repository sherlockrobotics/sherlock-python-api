"""Request models for Sherlock image annotations.

An annotation is a shape drawn on top of an image in Sherlock. Each kind of
annotation has its own request class and endpoint; :data:`CreateAnnotationRequest`
names any of them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, TypeAlias

__all__ = [
    "DEFAULT_ANNOTATION_COLOR",
    "CreateDistanceAnnotationRequest",
    "CreateAnnotationRequest",
]

#: RGBA hex colour used when none is given: opaque yellow.
DEFAULT_ANNOTATION_COLOR = "#FFFF00FF"


@dataclass
class CreateDistanceAnnotationRequest:
    """Payload for :meth:`sherlock_api.SherlockAPIClient.post_annotation_distance`.

    A line from ``(x1, y1)`` to ``(x2, y2)``, in image pixel coordinates, with a
    marker at each end. Colours are ``"#RRGGBBAA"`` hex strings.

    Args:
        name: Label shown with the annotation.
        x1: X coordinate of the start point.
        y1: Y coordinate of the start point.
        x2: X coordinate of the end point.
        y2: Y coordinate of the end point.
        line_color: Colour of the line.
        line_thickness: Thickness of the line, in pixels.
        head_color: Colour of the marker at the end point.
        head_length: Length of the end-point marker, in pixels.
        head_thickness: Thickness of the end-point marker, in pixels.
        tail_color: Colour of the marker at the start point.
        tail_length: Length of the start-point marker, in pixels.
        tail_thickness: Thickness of the start-point marker, in pixels.
    """

    name: str
    x1: float
    y1: float
    x2: float
    y2: float
    line_color: str = DEFAULT_ANNOTATION_COLOR
    line_thickness: int = 2
    head_color: str = DEFAULT_ANNOTATION_COLOR
    head_length: int = 10
    head_thickness: int = 2
    tail_color: str = DEFAULT_ANNOTATION_COLOR
    tail_length: int = 10
    tail_thickness: int = 2

    def to_dict(self) -> dict[str, Any]:
        """Serialize to the JSON body of ``POST /image/{id}/annotation/distance``."""
        return {
            "name": self.name,
            # The server parses coordinates as floats; send 20.0 rather than 20.
            "x1": float(self.x1),
            "y1": float(self.y1),
            "x2": float(self.x2),
            "y2": float(self.y2),
            "line_color": self.line_color,
            "line_thickness": self.line_thickness,
            "head_color": self.head_color,
            "head_length": self.head_length,
            "head_thickness": self.head_thickness,
            "tail_color": self.tail_color,
            "tail_length": self.tail_length,
            "tail_thickness": self.tail_thickness,
        }


#: Any annotation creation payload. Becomes a union as more kinds are supported.
CreateAnnotationRequest: TypeAlias = CreateDistanceAnnotationRequest
