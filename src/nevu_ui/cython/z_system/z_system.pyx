# distutils: language = c
# cython: boundscheck=False
# cython: wraparound=False
# cython: cdivision=True
# cython: nonecheck=False
# cython: initializedcheck=False

cimport cython

from nevu_ui.cython.vector2.vector2 cimport Vector2, nv_vector2_t
from nevu_ui.cython.rect.rect cimport Rect
from nevu_ui.cython.nevucobject.nevucobject cimport NevuCobject
from nevu_ui.core.enums import Bind
from cython.view cimport array

cdef class PointerRouter:
    def __init__(self):
        self.subscribers = []
        self.subs_indexes = {}
        self.skip_update = True
        self.dirty = True
        self.capacity = 0
        self.hovered_obj = None
        self.clicked_obj = None

    cdef inline void _create_arrays(self, int length):
        self.rects = array(shape=(length, 4), itemsize=sizeof(int), format="i")
        self.zs = array(shape=(length,), itemsize=sizeof(short), format="h")

    cdef inline void rebuild(self):
        cdef Py_ssize_t subs_length = len(self.subscribers)
        self.skip_update = subs_length == 0
        self.dirty = False
        if self.skip_update: return
        if subs_length > self.capacity or (self.capacity > 64 and subs_length * 4 < self.capacity):
            self.capacity = subs_length * 2
            self._create_arrays(self.capacity)
        cdef Py_ssize_t i
        cdef NevuCobject obj
        cdef Rect rect
        for i in range(subs_length):
            obj = self.subscribers[i]
            rect = obj.get_rect()
            self.rects[i, 0] = <int>rect.x
            self.rects[i, 1] = <int>rect.y
            self.rects[i, 2] = <int>rect.w
            self.rects[i, 3] = <int>rect.h
            self.zs[i] = <short>obj.c_get_param_value_direct("z")

    cpdef void add(self, NevuCobject nevu_object):
        if nevu_object in self.subs_indexes:
            return
        cdef Py_ssize_t idx = len(self.subscribers)
        self.subscribers.append(nevu_object)
        self.subs_indexes[nevu_object] = idx
        self.dirty = True

    cpdef void remove(self, NevuCobject nevu_object):
        idx_obj = self.subs_indexes.pop(nevu_object, None)
        if idx_obj is None:
            return
        cdef Py_ssize_t idx = <Py_ssize_t>idx_obj
        cdef Py_ssize_t last_idx = len(self.subscribers) - 1
        cdef NevuCobject last_obj
        if idx != last_idx:
            last_obj = self.subscribers[last_idx]
            self.subscribers[idx] = last_obj
            self.subs_indexes[last_obj] = idx
        self.subscribers.pop()
        self.dirty = True
        if self.hovered_obj is nevu_object:
            self.hovered_obj = None
        if self.clicked_obj is nevu_object:
            self.clicked_obj = None

    cpdef void mark_dirty(self):
        self.dirty = True

    cpdef void update_position(self, NevuCobject nevu_object):
        idx_obj = self.subs_indexes.get(nevu_object)
        if idx_obj is None: return
        if self.dirty: return
        cdef Py_ssize_t idx = <Py_ssize_t>idx_obj
        cdef nv_vector2_t pos = nevu_object.absolute_coordinates.data
        self.rects[idx, 0] = <int>pos.x
        self.rects[idx, 1] = <int>pos.y

    cpdef void update_rect(self, NevuCobject nevu_object):
        idx_obj = self.subs_indexes.get(nevu_object)
        if idx_obj is None: return
        if self.dirty: return
        cdef Py_ssize_t idx = <Py_ssize_t>idx_obj
        cdef Rect rect = nevu_object.get_rect()
        self.rects[idx, 0] = <int>rect.x
        self.rects[idx, 1] = <int>rect.y
        self.rects[idx, 2] = <int>rect.w
        self.rects[idx, 3] = <int>rect.h

    cpdef void update_z(self, NevuCobject nevu_object):
        idx_obj = self.subs_indexes.get(nevu_object)
        if idx_obj is None: return
        if self.dirty: return
        cdef Py_ssize_t idx = <Py_ssize_t>idx_obj
        self.zs[idx] = <short>nevu_object.c_get_param_value_direct("z")

    cpdef void update(self, NevuCobject nevu_object):
        idx_obj = self.subs_indexes.get(nevu_object)
        if idx_obj is None: return
        if self.dirty: return
        cdef Py_ssize_t idx = <Py_ssize_t>idx_obj
        cdef Rect rect = nevu_object.get_rect()
        self.rects[idx, 0] = <int>rect.x
        self.rects[idx, 1] = <int>rect.y
        self.rects[idx, 2] = <int>rect.w
        self.rects[idx, 3] = <int>rect.h
        self.zs[idx] = <short>nevu_object.c_get_param_value_direct("z")

    cdef inline Py_ssize_t get_winner_idx(self, nv_vector2_t mouse_pos):
        cdef int x, y, w, h
        cdef short best_z, z
        cdef Py_ssize_t best_idx, subs_length, i
        subs_length = len(self.subscribers)
        best_idx = -1
        best_z = -10000
        for i in range(subs_length):
            x = self.rects[i, 0]
            y = self.rects[i, 1]
            w = self.rects[i, 2]
            h = self.rects[i, 3]
            if x <= <int>mouse_pos.x < x + w and y <= <int>mouse_pos.y < y + h:
                z = self.zs[i]
                if z < best_z: continue
                best_idx = i
                best_z = z
        return best_idx

    def cycle(self, Vector2 mouse_pos, bint is_down, bint is_up, bint wheel_active, bint is_wheel_down):
        if self.dirty:
            self.rebuild()
        if self.skip_update:
            return
        cdef Py_ssize_t winner_idx = self.get_winner_idx(mouse_pos.data)
        cdef NevuCobject winner_obj = <NevuCobject>self.subscribers[winner_idx] if winner_idx != -1 else None
        cdef bint winner_available = winner_obj is not None

        if self.clicked_obj is None and winner_obj is not self.hovered_obj:
            if self.hovered_obj is not None:
                self.hovered_obj._unhover()
            if winner_available:
                winner_obj._hover()
            self.hovered_obj = winner_obj

        if is_down and winner_available:
            self.clicked_obj = winner_obj
            winner_obj._click()

        if is_up and self.clicked_obj is not None:
            if self.clicked_obj is winner_obj:
                self.clicked_obj._kup()
            else:
                self.clicked_obj._kup_abandon()
            self.clicked_obj = None

        if wheel_active and winner_available:
            winner_obj._notify(Bind.Scroll, is_wheel_down)

    def __contains__(self, other):
        return other in self.subs_indexes

    @property
    def hovered(self) -> NevuCobject | None:
        return self.hovered_obj

    @property
    def clicked(self) -> NevuCobject | None:
        return self.clicked_obj

    cpdef bint is_clicked(self, NevuCobject nevu_object):
        return nevu_object is not None and self.clicked_obj is nevu_object

    cpdef bint is_hovered(self, NevuCobject nevu_object):
        return nevu_object is not None and self.hovered_obj is nevu_object
