# Chương 9: Hartree-Fock cho helium và nitơ bằng PySCF
# Không chạy được trên trang Python trong trình duyệt. Ở đó hãy dùng ch09_helium.py, chỉ cần NumPy và SciPy.
try: from pyscf import gto, scf
except Exception: print("Trang này không có PySCF. Hãy chạy ch09_helium.py, hoặc dùng Google Colab sau khi chạy !pip install pyscf.")
else:
    for co_so in ("sto-3g", "cc-pvdz", "cc-pvtz", "cc-pvqz", "cc-pv5z"):
        mf = scf.RHF(gto.M(atom="He", basis=co_so, verbose=0)); E = mf.kernel(); D = mf.make_rdm1()
        K = (D*mf.mol.intor("int1e_kin")).sum(); print(f"{co_so:8s} E = {E:.5f} Hartree, V/K = {(E - K)/K:.4f}")
    for spin in (0, 1, 3):
        try: m = gto.M(atom="N", basis="cc-pvtz", spin=spin, verbose=0); print("nitơ, spin =", spin, "E =", round(scf.UHF(m).kernel(), 5))
        except RuntimeError as loi: print("nitơ, spin =", spin, "báo lỗi:", str(loi).strip().splitlines()[0])
