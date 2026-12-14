cimport cython

from nevu_ui.cython.vector2.vector2 cimport Vector2, nv_vector2_t
from nevu_ui.cython.rect.rect cimport Rect
from nevu_ui.cython.nevucobject.nevucobject cimport NevuCobject

cdef class PointerRouter:
    cdef list subscribers
    cdef dict subs_indexes
    cdef int[:, ::1] rects
    cdef short[::1] zs
    cdef bint skip_update, dirty
    cdef int capacity
    cdef NevuCobject hovered_obj
    cdef NevuCobject clicked_obj

    cdef void _create_arrays(self, int length)
    cdef void rebuild(self)
    cdef Py_ssize_t get_winner_idx(self, nv_vector2_t mouse_pos)

    cpdef void add(self, NevuCobject nevu_object)
    cpdef void remove(self, NevuCobject nevu_object)
    cpdef void mark_dirty(self)
    cpdef void update_position(self, NevuCobject nevu_object)
    cpdef void update_rect(self, NevuCobject nevu_object)
    cpdef void update_z(self, NevuCobject nevu_object)
    cpdef void update(self, NevuCobject nevu_object)
    cpdef bint is_clicked(self, NevuCobject nevu_object)
    cpdef bint is_hovered(self, NevuCobject nevu_object)
