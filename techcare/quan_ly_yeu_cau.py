"""Câu 3 & Câu 4: Quản lý yêu cầu hỗ trợ với chức năng Hoàn tác / Làm lại."""


class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        """Thêm mã yêu cầu vào cuối danh sách và ghi vào lịch sử."""
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        # HOAN_THIEN (Câu 4c: xoá lịch sử làm lại khi có thao tác mới)
        self._lam_lai.clear()
        return True

    def xoa_yeu_cau(self, ma):
        # HOAN_THIEN (Câu 3b & Câu 4c)
        if ma not in self.ds_yeu_cau:
            return False
        vi_tri = self.ds_yeu_cau.index(ma)
        self.ds_yeu_cau.pop(vi_tri)
        self._lich_su.append(("xoa", ma, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        # HOAN_THIEN (Câu 3c & Câu 4a)
        if not self._lich_su:
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            if self.ds_yeu_cau and self.ds_yeu_cau[-1] == ma:
                self.ds_yeu_cau.pop()
            else:
                self.ds_yeu_cau.remove(ma)
            self._lam_lai.append(("them", ma))
            return ma
        _, ma, vi_tri = thao_tac
        self.ds_yeu_cau.insert(vi_tri, ma)
        self._lam_lai.append(("xoa", ma, vi_tri))
        return ma

    def lam_lai(self):
        # HOAN_THIEN (Câu 4b)
        if not self._lam_lai:
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "them":
            ma = thao_tac[1]
            self.ds_yeu_cau.append(ma)
            self._lich_su.append(("them", ma))
            return ma
        _, ma, vi_tri = thao_tac
        self.ds_yeu_cau.pop(vi_tri)
        self._lich_su.append(("xoa", ma, vi_tri))
        return ma
