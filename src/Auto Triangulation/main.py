bl_info = {
    "name": "Fan Triangulate",
    "author": "Anastasiia Lipenko",
    "version": (2, 0, 0),
    "blender": (5, 0, 0),
    "location": "Edit Mode > Mesh > Fan Triangulate",
    "description": "Fan triangulation of a face from a chosen vertex",
    "category": "Mesh",
}

import bpy
import bmesh


class MESH_OT_fan_triangulate(bpy.types.Operator):
    bl_idname = "mesh.fan_triangulate"
    bl_label = "Fan Triangulate"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        obj = context.object
        return obj and obj.type == 'MESH' and obj.mode == 'EDIT'

    def execute(self, context):
        obj = context.object
        bm = bmesh.from_edit_mesh(obj.data)

        face = None
        vert = None
        for elem in reversed(bm.select_history):
            if vert is None and isinstance(elem, bmesh.types.BMVert):
                vert = elem
            elif face is None and isinstance(elem, bmesh.types.BMFace):
                face = elem

        if face is None:
            self.report({'WARNING'}, "Select a face first")
            return {'CANCELLED'}
        if vert is None:
            self.report({'WARNING'}, "Select a vertex on that face")
            return {'CANCELLED'}
        if vert not in face.verts:
            self.report({'WARNING'}, "Vertex does not belong to the face")
            return {'CANCELLED'}
        if len(face.verts) <= 3:
            self.report({'INFO'}, "Face is already a triangle")
            return {'CANCELLED'}

        verts = [l.vert for l in face.loops]
        n = len(verts)
        start = verts.index(vert)
        verts = verts[start:] + verts[:start]

        mat = face.material_index
        smooth = face.smooth

        bmesh.ops.delete(bm, geom=[face], context='FACES_ONLY')

        origin = verts[0]
        created = []
        for i in range(1, n - 1):
            try:
                f = bm.faces.new((origin, verts[i], verts[i + 1]))
                f.material_index = mat
                f.smooth = smooth
                created.append(f)
            except ValueError:
                pass

        if created:
            bmesh.ops.recalc_face_normals(bm, faces=created)

        bmesh.update_edit_mesh(obj.data)
        return {'FINISHED'}


def menu_func(self, context):
    self.layout.operator(MESH_OT_fan_triangulate.bl_idname)


def register():
    bpy.utils.register_class(MESH_OT_fan_triangulate)
    bpy.types.VIEW3D_MT_edit_mesh.append(menu_func)


def unregister():
    bpy.types.VIEW3D_MT_edit_mesh.remove(menu_func)
    bpy.utils.unregister_class(MESH_OT_fan_triangulate)


if __name__ == "__main__":
    register()
