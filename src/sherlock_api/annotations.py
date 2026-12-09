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
    "DEFAULT_AREA_COLOR",
    "CreateDistanceAnnotationRequest",
    "CreateAreaAnnotationRequest",
    "CreateAnnotationRequest",
]

#: RGBA hex colour of lines and end markers when none is given: opaque yellow.
DEFAULT_ANNOTATION_COLOR = "#FFFF00FF"
#: RGBA hex colour of an area's fill and corners when none is given: opaque red.
DEFAULT_AREA_COLOR = "#FF0000FF"


@dataclass
class _LineAnnotationFields:
    """Fields shared by every annotation drawn from two points.

    Not part of the public API; it exists so the request classes serialize the
    shared fields identically.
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
        """Serialize the shared fields."""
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


@dataclass
class CreateDistanceAnnotationRequest(_LineAnnotationFields):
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

    def to_dict(self) -> dict[str, Any]:
        """Serialize to the JSON body of ``POST /image/{id}/annotation/distance``."""
        return super().to_dict()


@dataclass
class CreateAreaAnnotationRequest(_LineAnnotationFields):
    """Payload for :meth:`sherlock_api.SherlockAPIClient.post_annotation_area`.

    A rectangle with opposite corners ``(x1, y1)`` and ``(x2, y2)``, in image
    pixel coordinates. Colours are ``"#RRGGBBAA"`` hex strings; use a low alpha
    for ``fill_color`` to keep the image visible underneath.

    The ``head_*`` and ``tail_*`` fields are required by the server but are not
    stored or drawn for an area; the defaults are fine to leave as they are.

    Args:
        name: Label shown with the annotation.
        x1: X coordinate of the first corner.
        y1: Y coordinate of the first corner.
        x2: X coordinate of the opposite corner.
        y2: Y coordinate of the opposite corner.
        line_color: Colour of the outline.
        line_thickness: Thickness of the outline, in pixels.
        head_color: Required by the server; not used for an area.
        head_length: Required by the server; not used for an area.
        head_thickness: Required by the server; not used for an area.
        tail_color: Required by the server; not used for an area.
        tail_length: Required by the server; not used for an area.
        tail_thickness: Required by the server; not used for an area.
        fill_color: Colour the rectangle is filled with.
        corner_color: Colour of the corner handles.
        corner_radius: Radius of the rounded corners, in pixels; ``0`` is square.
        selected_corner_color: ``corner_color`` while the annotation is selected.
        selected_line_color: ``line_color`` while the annotation is selected.
        selected_fill_color: ``fill_color`` while the annotation is selected.
    """

    fill_color: str = DEFAULT_AREA_COLOR
    corner_color: str = DEFAULT_AREA_COLOR
    corner_radius: int = 0
    selected_corner_color: str = DEFAULT_AREA_COLOR
    selected_line_color: str = DEFAULT_AREA_COLOR
    selected_fill_color: str = DEFAULT_AREA_COLOR

    def to_dict(self) -> dict[str, Any]:
        """Serialize to the JSON body of ``POST /image/{id}/annotation/area``."""
        return {
            **super().to_dict(),
            "fill_color": self.fill_color,
            "corner_color": self.corner_color,
            "corner_radius": self.corner_radius,
            "selected_corner_color": self.selected_corner_color,
            "selected_line_color": self.selected_line_color,
            "selected_fill_color": self.selected_fill_color,
        }


#: Any annotation creation payload.
CreateAnnotationRequest: TypeAlias = (
    CreateDistanceAnnotationRequest | CreateAreaAnnotationRequest
)
