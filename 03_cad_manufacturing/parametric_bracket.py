#!/usr/bin/env python3
"""
Parametric Industrial Mounting Bracket Generator
Uses build123d & OpenCASCADE engine to produce lossless B-Rep CAD solids.
Generates:
1. bracket_60x40x15.step - ISO 10303-21 AP214 B-Rep Solid CAD file
2. bracket_60x40x15.stl  - 3D Printing Triangular Mesh
3. bracket_spec.json     - Parametric Engineering Dimensions & Mass Properties
"""

import json
import os
from build123d import *

def build_bracket():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    
    length = 60.0  # mm
    width = 40.0   # mm
    height = 15.0  # mm
    hole_radius = 4.5 # M8 through hole (radius 4.5mm)
    hole_spacing = 36.0 # mm
    fillet_radius = 5.0 # mm
    
    print(f"Building parametric bracket: {length}x{width}x{height} mm...")
    
    with BuildPart() as p:
        # Base block
        Box(length, width, height, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # Fillet vertical edges
        vertical_edges = p.edges().filter_by(Axis.Z)
        fillet(vertical_edges, radius=fillet_radius)
        # Mounting holes
        with Locations((-hole_spacing / 2, 0, 0), (hole_spacing / 2, 0, 0)):
            Hole(radius=hole_radius, depth=height)
            # Counterbore recess for bolt heads
            with Locations((0, 0, height - 4.0)):
                Hole(radius=7.5, depth=4.0)

    part = p.part
    vol = part.volume
    bbox = part.bounding_box()
    faces_count = len(part.faces())
    edges_count = len(part.edges())
    
    print(f"B-Rep Topology: {faces_count} faces, {edges_count} edges, Volume: {vol:.2f} mm^3")
    
    step_path = os.path.join(output_dir, "bracket_60x40x15.step")
    stl_path = os.path.join(output_dir, "bracket_60x40x15.stl")
    spec_path = os.path.join(output_dir, "bracket_spec.json")
    
    export_step(part, step_path)
    print(f"[1/3] Exported STEP Solid: {step_path}")
    
    export_stl(part, stl_path)
    print(f"[2/3] Exported STL Mesh: {stl_path}")
    
    # 6061-T6 Aluminum Density = 2.70 g/cm^3 = 0.0027 g/mm^3
    density_al6061 = 0.0027
    mass_grams = vol * density_al6061
    
    spec = {
        "part_name": "Industrial_Mounting_Bracket_60x40x15",
        "standard": "ISO 10303-21 AP214",
        "nominal_dimensions_mm": {
            "length": length,
            "width": width,
            "height": height,
            "hole_diameter": hole_radius * 2,
            "hole_center_distance": hole_spacing,
            "corner_fillet_radius": fillet_radius,
            "counterbore_diameter": 15.0,
            "counterbore_depth": 4.0
        },
        "topology": {
            "solid_faces": faces_count,
            "solid_edges": edges_count,
            "volume_mm3": round(vol, 2),
            "surface_area_mm2": round(part.area, 2)
        },
        "material_properties": {
            "material": "Aluminum 6061-T6",
            "density_g_cm3": 2.70,
            "estimated_mass_grams": round(mass_grams, 2)
        },
        "bounding_box_mm": {
            "x_min": round(bbox.min.X, 2),
            "x_max": round(bbox.max.X, 2),
            "y_min": round(bbox.min.Y, 2),
            "y_max": round(bbox.max.Y, 2),
            "z_min": round(bbox.min.Z, 2),
            "z_max": round(bbox.max.Z, 2)
        }
    }
    
    with open(spec_path, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=2, ensure_ascii=False)
    print(f"[3/3] Exported CAD Spec: {spec_path}")

if __name__ == "__main__":
    build_bracket()
