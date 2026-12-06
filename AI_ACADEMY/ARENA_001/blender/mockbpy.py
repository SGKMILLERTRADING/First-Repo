"""Strict mock of the bpy surface Werewolf_Builder.py uses.

Real bmesh.ops return dicts; real matrices do matrix maths. This mock does
too, and it REJECTS unknown attributes on ParticleSettings, so a typo in the
builder surfaces here rather than in Blender.
"""
import sys
import types
import math


class Vector:
    def __init__(self, t=(0, 0, 0)):
        if isinstance(t, Vector):
            t = t.t
        self.t = tuple(float(x) for x in t)

    def __getitem__(self, i):
        return self.t[i]

    @property
    def x(self):
        return self.t[0]

    @property
    def y(self):
        return self.t[1]

    @property
    def z(self):
        return self.t[2]

    def __len__(self):
        return len(self.t)

    def __iter__(self):
        return iter(self.t)

    def __add__(self, o):
        return Vector([a + b for a, b in zip(self.t, o.t)])

    def __sub__(self, o):
        return Vector([a - b for a, b in zip(self.t, o.t)])

    def __mul__(self, s):
        return Vector([a * s for a in self.t])

    __rmul__ = __mul__

    @property
    def length(self):
        return math.sqrt(sum(a * a for a in self.t))

    def normalized(self):
        l = self.length or 1.0
        return Vector([a / l for a in self.t])

    def to_track_quat(self, a, b):
        return Quat()

    def __repr__(self):
        return "Vector(%r)" % (self.t,)


class Quat:
    def to_matrix(self):
        return Matrix()

    def to_euler(self):
        return Euler()

    def to_4x4(self):
        return Matrix()


class Matrix:
    """Carries translation and scale so bmesh ops can place real geometry."""
    def __init__(self, trans=(0.0, 0.0, 0.0), scale=(1.0, 1.0, 1.0)):
        self.trans = tuple(float(x) for x in trans)
        self.scale = tuple(float(x) for x in scale)

    def __matmul__(self, o):
        if isinstance(o, Vector):
            return Vector([o.t[i] * self.scale[i] + 0.0 for i in range(3)])
        if isinstance(o, Matrix):
            return Matrix(
                trans=[self.trans[i] + o.trans[i] for i in range(3)],
                scale=[self.scale[i] * o.scale[i] for i in range(3)])
        return Matrix()

    def to_4x4(self):
        return self

    def to_3x3(self):
        return self

    @staticmethod
    def Translation(v):
        return Matrix(trans=v.t if hasattr(v, 't') else v)

    @staticmethod
    def Diagonal(v):
        return Matrix(scale=v.t[:3] if hasattr(v, 't') else v[:3])


class Euler:
    def __init__(self, t=(0, 0, 0)):
        self.t = t

    def to_matrix(self):
        return Matrix()


class BMVert:
    def __init__(self, co):
        self.co = co
        self.index = 0


class BMesh:
    def __init__(self):
        self.verts = []
        self.faces = []

    def to_mesh(self, me):
        me.vertices = [types.SimpleNamespace(co=v.co, index=i, groups=[])
                       for i, v in enumerate(self.verts)]
        me.polygons = self.faces

    def free(self):
        pass

    def _add(self, n):
        start = len(self.verts)
        for _ in range(n):
            self.verts.append(BMVert(Vector((0, 0, 0))))
        return start


class BMOps:
    @staticmethod
    def create_uvsphere(bm, u_segments, v_segments, radius=None,
                        diameter=None, matrix=None):
        assert radius is not None or diameter is not None, "needs radius or diameter"
        assert matrix is not None, "needs matrix"
        r = radius if radius is not None else diameter * 0.5
        cx, cy, cz = matrix.trans
        sx, sy, sz = matrix.scale
        n = u_segments * (v_segments - 1)
        start = len(bm.verts)
        for i in range(n):
            # spread vertices around the ellipsoid surface
            u = (i % u_segments) / float(u_segments) * 2.0 * math.pi
            v = ((i // u_segments) + 1) / float(v_segments) * math.pi
            x = cx + r * sx * math.sin(v) * math.cos(u)
            y = cy + r * sy * math.sin(v) * math.sin(u)
            z = cz + r * sz * math.cos(v)
            bm.verts.append(BMVert(Vector((x, y, z))))
        return {"verts": bm.verts[start:]}

    @staticmethod
    def create_cone(bm, cap_ends, cap_tris, segments, radius1=None,
                    radius2=None, diameter1=None, diameter2=None,
                    depth=None, matrix=None):
        assert depth is not None and depth > 0, "cone needs positive depth"
        assert matrix is not None, "cone needs matrix"
        if radius1 is not None:
            assert radius1 > 0, "radius1 must be positive"
            assert radius2 >= 0, "radius2 must be non-negative"
        cx, cy, cz = matrix.trans
        sx, sy, sz = matrix.scale
        half = depth * 0.5
        start = len(bm.verts)
        for end in (-1.0, 1.0):
            rr = (radius1 if radius1 is not None else 0.01) if end < 0 else \
                 (radius2 if radius2 is not None else 0.01)
            for i in range(segments):
                a = i / float(segments) * 2.0 * math.pi
                bm.verts.append(BMVert(Vector((
                    cx + rr * sx * math.cos(a),
                    cy + rr * sy * math.sin(a),
                    cz + end * half * sz))))
        return {"verts": bm.verts[start:]}


bmesh_mod = types.ModuleType("bmesh")
bmesh_mod.new = lambda: BMesh()
bmesh_mod.ops = BMOps()

mathutils = types.ModuleType("mathutils")
mathutils.Vector = Vector
mathutils.Matrix = Matrix
mathutils.Euler = Euler


class NodeSock:
    def __init__(self, name, default=None):
        self.name = name
        self.default_value = default


class Node:
    def __init__(self, ntype):
        self.bl_idname = ntype
        self.name = ntype
        self.location = (0, 0)
        self.inputs = {}
        self.outputs = {0: types.SimpleNamespace(default_value=None)}

    def add_input(self, name, default=None):
        self.inputs[name] = NodeSock(name, default)

    def __getitem__(self, k):
        return self.outputs[k]


class NodeCollection:
    def __init__(self):
        self.items = []

    def new(self, t):
        n = Node(t)
        if t == "ShaderNodeBsdfPrincipled":
            for nm, dv in [("Base Color", (0.8, 0.8, 0.8, 1)),
                           ("Roughness", 0.5),
                           ("Metallic", 0.0),
                           ("Specular IOR Level", 0.5),
                           ("Subsurface Weight", 0.0),
                           ("Emission Color", (0, 0, 0, 1)),
                           ("Emission Strength", 1.0)]:
                n.add_input(nm, dv)
        elif t == "ShaderNodeBsdfDiffuse":
            n.add_input("Color", (0.8, 0.8, 0.8, 1))
        elif t == "ShaderNodeOutputMaterial":
            n.add_input("Surface", None)
        self.items.append(n)
        return n

    def get(self, k):
        for n in self.items:
            if n.name == k:
                return n
        return None

    def __iter__(self):
        return iter(list(self.items))

    def remove(self, n):
        if n in self.items:
            self.items.remove(n)


class LinkCollection:
    def __init__(self):
        self.count = 0

    def new(self, a, b):
        self.count += 1
        return True


class NodeTree:
    def __init__(self):
        self.nodes = NodeCollection()
        self.links = LinkCollection()


class Material:
    def __init__(self, name):
        self.name = name
        self.use_nodes = False
        self.node_tree = NodeTree()


class MaterialStore:
    def __init__(self):
        self.d = {}

    def get(self, k):
        return self.d.get(k)

    def new(self, k):
        m = Material(k)
        self.d[k] = m
        return m

    def remove(self, m):
        self.d.pop(m.name, None)


class TexStore:
    def __init__(self):
        self.d = {}

    def new(self, k, type=None):
        t = types.SimpleNamespace(name=k, type=type)
        self.d[k] = t
        return t


class Mesh:
    def __init__(self, name):
        self.name = name
        self.vertices = []
        self.polygons = []
        self.materials = []
        self.uv_layers = []


class MeshStore:
    def __init__(self):
        self.d = {}

    def new(self, name):
        m = Mesh(name)
        self.d[name] = m
        return m

    def remove(self, m):
        self.d.pop(m.name, None)


class Modifier:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.mode = None
        self.voxel_size = None
        self.use_smooth_shade = None
        self.factor = None
        self.iterations = None
        self.texture = None
        self.strength = None
        self.mid_level = None


class ModifierList:
    """Mirrors Blender: adding a PARTICLE_SYSTEM modifier creates a particle
    system on the object, which is why the builder reads
    ob.particle_systems[-1] straight afterwards."""
    def __init__(self, owner=None):
        self.items = []
        self.owner = owner

    def new(self, name, type):
        m = Modifier(name, type)
        self.items.append(m)
        if type == 'PARTICLE_SYSTEM' and self.owner is not None:
            self.owner.particle_systems.append(ParticleSystem())
        return m

    def __iter__(self):
        return iter(self.items)


class VertexGroups:
    def __init__(self):
        self.created = []

    def new(self, name):
        self.created.append(name)
        return types.SimpleNamespace(name=name, add=lambda *a, **k: None)


class ParticleSettings:
    ALLOWED = {
        'name', 'type', 'count', 'hair_length', 'emit_from',
        'use_advanced_hair', 'distribution', 'use_even_distribution',
        'root_radius', 'tip_radius', 'radius_scale', 'child_type',
        'child_percent', 'rendered_child_count', 'virtual_parents',
        'clump_factor', 'clump_shape', 'roughness_1', 'roughness_1_size',
        'roughness_endpoint', 'tip_random', 'vertex_group_length',
        'display_step', 'render_step', 'material_slot',
    }

    def __init__(self):
        object.__setattr__(self, '_set', {})

    def __setattr__(self, k, v):
        if k.startswith('_') or k in self.ALLOWED:
            self._set[k] = v
        else:
            raise AttributeError(
                "ParticleSettings has no attribute '%s' (mock rejects it)" % k)

    def __getattr__(self, k):
        if k.startswith('_'):
            raise AttributeError(k)
        return self._set.get(k)


class ParticleSystem:
    def __init__(self):
        self.settings = ParticleSettings()


class Object:
    def __init__(self, name, data):
        self.name = name
        self.data = data
        self.location = Vector((0, 0, 0))
        self.rotation_euler = Euler()
        self.matrix_world = Matrix()
        self.modifiers = ModifierList(owner=self)
        self.vertex_groups = VertexGroups()
        self.particle_systems = []

    def select_set(self, v):
        pass


class ObjectStore:
    def __init__(self):
        self.d = {}

    def new(self, name, data):
        o = Object(name, data)
        self.d[name] = o
        return o

    def remove(self, o, do_unlink=False):
        self.d.pop(o.name, None)

    def get(self, k):
        return self.d.get(k)

    def values(self):
        return list(self.d.values())


class ObjectLinker:
    """Mirrors bpy_prop_collection: has .link() and is iterable."""
    def __init__(self):
        self.items = []

    def link(self, ob):
        self.items.append(ob)

    def __iter__(self):
        return iter(list(self.items))

    def __len__(self):
        return len(self.items)


class Collection:
    def __init__(self, name):
        self.name = name
        self.objects = ObjectLinker()


class ColStore:
    def __init__(self):
        self.d = {}
        self.order = []

    def new(self, name):
        c = Collection(name)
        self.d[name] = c
        self.order.append(c)
        return c

    def get(self, k):
        return self.d.get(k)

    def remove(self, c):
        self.d.pop(c.name, None)
        if c in self.order:
            self.order.remove(c)

    def __iter__(self):
        return iter(list(self.order))


class World:
    def __init__(self, name):
        self.name = name
        self.use_nodes = False
        self.node_tree = NodeTree()


class Render:
    def __init__(self):
        object.__setattr__(self, 'engine', "BLENDER_EEVEE")
        object.__setattr__(self, 'resolution_x', 1920)
        object.__setattr__(self, 'resolution_y', 1080)
        object.__setattr__(self, 'film_transparent', False)

    def __setattr__(self, k, v):
        if k == 'engine' and isinstance(v, str):
            if not v.startswith('BLENDER_'):
                raise AttributeError("bad engine name %r" % v)
        object.__setattr__(self, k, v)


class Scene:
    def __init__(self):
        self.render = Render()
        self.world = None
        self.camera = None
        self.collection = types.SimpleNamespace(
            children=types.SimpleNamespace(link=lambda c: None))


class Data:
    def __init__(self):
        self.collections = ColStore()  # store
        self.objects = ObjectStore()
        self.meshes = MeshStore()
        self.materials = MaterialStore()
        self.textures = TexStore()
        self.cameras = types.SimpleNamespace(
            new=lambda n: types.SimpleNamespace(name=n, lens=50))
        self.lights = types.SimpleNamespace(
            new=lambda n, type=None: types.SimpleNamespace(
                name=n, energy=0, color=(1, 1, 1), size=1))
        self.worlds = types.SimpleNamespace(get=lambda k: None, new=World)


class BpyTypes:
    Mesh = Mesh

    class Object:
        pass


bpy = types.ModuleType("bpy")
bpy.types = BpyTypes
bpy.data = Data()
bpy.context = types.SimpleNamespace(
    scene=Scene(),
    object=None,
    selected_objects=[],
    view_layer=types.SimpleNamespace(
        objects=types.SimpleNamespace(active=None)),
    temp_override=None,
)
bpy.ops = types.SimpleNamespace(object=types.SimpleNamespace(
    modifier_apply=lambda modifier: None,
    mode_set=lambda mode: None))
bpy.app = types.SimpleNamespace(version_string="4.2.0-mock")

sys.modules["bpy"] = bpy
sys.modules["bmesh"] = bmesh_mod
sys.modules["mathutils"] = mathutils
