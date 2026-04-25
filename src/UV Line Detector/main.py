bl_info = {
    "name": "UV Line Detector",
    "author": "Anastasiia Lipenko",
    "version": (1, 1, 1),
    "blender": (2, 80, 0),
    "location": "UV Editor > Sidebar > UV Line Detector",
    "description": "Detect and select nearly-axis-aligned UV edge segments (small angular deviations)",
    "category": "UV",
}

import bpy
import bmesh
import math
from bpy_extras.bmesh_utils import bmesh_linked_uv_islands


def get_uv_shells(bm, uv_layer):
    """Возвращает список UV-островов"""
    islands = bmesh_linked_uv_islands(bm, uv_layer)
    return islands


class UV_OT_LineDetector(bpy.types.Operator):
    bl_idname = "uv.line_detector"
    bl_label = "Detect Nearly-Aligned Points"
    bl_description = "Manually trigger detection of nearly-axis-aligned UV edge segments"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj is not None and obj.type == 'MESH'

    def execute(self, context):
        for obj in [o for o in context.selected_objects if o.type == 'MESH']:
            context.view_layer.objects.active = obj
            bpy.ops.object.mode_set(mode='EDIT')

            highlightNonParallelLines(self, obj, context)

        
        return {'FINISHED'}


def highlightNonParallelLines(self, obj, context):
    me = obj.data

    bm = bmesh.from_edit_mesh(me)

    uv_layer = bm.loops.layers.uv.active
    if uv_layer is None:
        self.report({'ERROR'}, "Нет активного UV слоя")
        return {'CANCELLED'}

    tolerance = context.scene.uv_line_detector_tolerance
    min_tolerance = context.scene.uv_line_detector_min_tolerance
    islands = get_uv_shells(bm, uv_layer)

    for island in islands:
        for face in island:
            loops = face.loops
            n = len(loops)
            for i in range(n):
                uv_current = loops[i][uv_layer].uv
                uv_next = loops[(i + 1) % n][uv_layer].uv
                
                dx = abs(uv_next.x - uv_current.x)
                dy = abs(uv_next.y - uv_current.y)

                if dx < min_tolerance and dy < min_tolerance:
                    continue

                if dx > min_tolerance and dx <= tolerance or dy > min_tolerance and dy <= tolerance:
                    loops[i][uv_layer].select = True
                    loops[(i + 1) % n][uv_layer].select = True
        bmesh.update_edit_mesh(me)


class UV_PT_LineDetectorPanel(bpy.types.Panel):
    bl_label = "UV Line Detector"
    bl_idname = "UV_PT_line_detector"
    bl_space_type = 'IMAGE_EDITOR'
    bl_region_type = 'UI'
    bl_category = 'UV Line Detector'

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.label(text="Detection Settings:")
        layout.prop(scene, "uv_line_detector_tolerance", text="Max Tolerance (deg)")
        layout.prop(scene, "uv_line_detector_min_tolerance", text="Min Tolerance (deg)")

        layout.separator()
        layout.operator("uv.line_detector", icon='SELECT_SET')


classes = (UV_OT_LineDetector, UV_PT_LineDetectorPanel)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.uv_line_detector_tolerance = bpy.props.FloatProperty(
        name="Tolerance (deg)",
        description="Maximum angular deviation from X or Y (in degrees) to detect near-axis segments",
        default=1.0,
        min=0.00000001,
        max=45.0,
        precision=3
    )

    bpy.types.Scene.uv_line_detector_min_tolerance = bpy.props.FloatProperty(
        name="Min Tolerance (deg)",
        description="Minimum angular deviation from X or Y (in degrees) to detect near-axis segments",
        default=1.0,
        min=0.00000001,
        max=45.0,
        precision=3
    )


def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)

    del bpy.types.Scene.uv_line_detector_tolerance
    del bpy.types.Scene.uv_line_detector_min_tolerance


if __name__ == "__main__":
    register()
