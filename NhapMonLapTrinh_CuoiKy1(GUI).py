import pandas as pd #module thêm chức năng tạo bảng
import os #module thêm chức năng từ hệ điều hành



#các module bổ sung cho giao diện GUI
import tkinter #module thư viện GUI cơ bản của python
import io #tạo bộ đệm chuỗi để "hứng" nội dung print() của các Method
import sys #đọc tham số dòng lệnh (chạy chế độ console bằng: python file.py --console)
import builtins #tạm thay hàm input() khi gọi HocSinh.topbot() từ GUI
import contextlib #chuyển hướng print() vào bộ đệm
from tkinter import ttk, messagebox #widget hiện đại (bảng, nút) và hộp thoại thông báo



#cho pandas in bảng rộng hơn, không bị xuống dòng trong khung kết quả
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)



#lập class HocSinh hỗ trợ cho việc lưu trữ và quản lý thông tin sinh viên
#lưu ý vai trò của từng đối tượng (chữ self trong cặp ngoặc của các Method) mà các Method sẽ được sử dụng lên:
#   đối tượng của truyxuat() chỉ cần mã sinh viên, sử dụng để rút thông tin sinh viên mang mã đó
#   đối tượng của them() cần có đầy đủ thông tin
#   đối tượng của xoa() chỉ cần mã sinh viên để xác định thông tin của ai sẽ bị xóa
#   đối tượng của chinhsua() cần đầy đủ thông tin, với mã sinh viên LÀ 1 mã PHẢI CÓ trong danh sách
class HocSinh:
    ThongTin={"MaSV":[],"HoTen":[],"DiemCoSo":[],"DiemChuyenNganh":[],"DiemCuoiKy":[]}



    #thiết lập Attribute cho thông tin sinh viên bao gồm định dạng thông tin & giá trị mặc định (None=...)
    def __init__(self,masv:str|None="X",hoten:str|None="X",diemcs:float|None=0,diemcn:float|None=0):
        self.masv=masv #mã sinh viên
        self.hoten=hoten #họ tên
        self.diemcs=diemcs #điểm cơ sở
        self.diemcn=diemcn #điểm chuyên ngành
        self.cuoiky=diemcs*0.4+diemcn*0.6 #điểm cuối kỳ



    #Method truy xuất thông tin sinh viên
    def truyxuat(self):
        for i in range(len(HocSinh.ThongTin["MaSV"])):
            a=HocSinh.ThongTin["MaSV"][i]
            b=HocSinh.ThongTin["HoTen"][i]
            c=HocSinh.ThongTin["DiemCoSo"][i]
            d=HocSinh.ThongTin["DiemChuyenNganh"][i]
            e=HocSinh.ThongTin["DiemCuoiKy"][i]
            if self.masv not in HocSinh.ThongTin["MaSV"]:
                return print("Khong co sinh vien mang ma nay")
            elif self.masv==a:
                truy={"MaSV":[a],"HoTen":[b],"DiemCoSo":[c],"DiemChuyenNganh":[d],"DiemCuoiKy":[e]}
                print(pd.DataFrame(truy))



    #Method thêm thông tin sinh viên vào danh sách
    def them(self):
        #xét xem có trùng mã sinh viên với ai không
        for i in range(len(HocSinh.ThongTin["MaSV"])):
            if self.masv=="X" or self.masv==HocSinh.ThongTin["MaSV"][i]:
                return print("Khong hop le")
        HocSinh.ThongTin["MaSV"].append(self.masv)
        HocSinh.ThongTin["HoTen"].append(self.hoten)
        HocSinh.ThongTin["DiemCoSo"].append(self.diemcs)
        HocSinh.ThongTin["DiemChuyenNganh"].append(self.diemcn)
        HocSinh.ThongTin["DiemCuoiKy"].append(self.cuoiky)



    #Method xóa thông tin sinh viên (chưa có backup, tính năng undo do đó xóa là mất, nên chọn cho đúng)
    def xoa(self):
        for i in range(len(HocSinh.ThongTin["MaSV"])): #hàm len khi này trả về độ dài ban đầu trước khi xóa
            if self.masv==HocSinh.ThongTin["MaSV"][i]: #lấy index trong danh sách ban đầu
                HocSinh.ThongTin["MaSV"].pop(i)
                HocSinh.ThongTin["HoTen"].pop(i)
                HocSinh.ThongTin["DiemCoSo"].pop(i)
                HocSinh.ThongTin["DiemChuyenNganh"].pop(i)
                HocSinh.ThongTin["DiemCuoiKy"].pop(i)
                return print("Da xoa") #ngưng ngay sau khi xóa, tránh tình trạng tràn index do lệnh for tiếp tục chạy đến khi hết độ dài danh sách cũ



    #Method chỉnh sửa (kèm truy xuất theo dõi) (chưa thể sửa mã sinh viên, nên nhập đúng từ đầu)
    def chinhsua(self):
        for i in range(len(HocSinh.ThongTin["MaSV"])):
            if self.masv==HocSinh.ThongTin["MaSV"][i]:
                HocSinh.ThongTin["HoTen"][i]=self.hoten #sửa họ tên
                HocSinh.ThongTin["DiemCoSo"][i]=self.diemcs #sửa điểm cơ sở
                HocSinh.ThongTin["DiemChuyenNganh"][i]=self.diemcn #sửa điểm chuyên ngành
                HocSinh.ThongTin["DiemCuoiKy"][i]=self.cuoiky #sửa điểm cuối kỳ
                return self.truyxuat()



    #Method lập danh sách sinh viên
    def danhsach():
        if pd.DataFrame(HocSinh.ThongTin).empty:
            return print("Khong co thong tin")
        else:
            return print("Danh sach:\n",pd.DataFrame(HocSinh.ThongTin))



    #Method xác định sinh viên có điểm cuối kỳ cao nhất & thấp nhất
    def topbot():
        if len(HocSinh.ThongTin["DiemCuoiKy"])==0:
            return print("Chua co thong tin")
        diemcao=max(HocSinh.ThongTin["DiemCuoiKy"]) #điểm số cao nhất
        diemthap=min(HocSinh.ThongTin["DiemCuoiKy"]) #điểm số thấp nhất
        hscao={"MaSV":[],"HoTen":[],"DiemCoSo":[],"DiemChuyenNganh":[],"DiemCuoiKyCaoNhat":[]}
        hsthap={"MaSV":[],"HoTen":[],"DiemCoSo":[],"DiemChuyenNganh":[],"DiemCuoiKyThapNhat":[]}

        #lấy thông tin từ danh sách sinh viên
        for i in range(len(HocSinh.ThongTin["DiemCuoiKy"])):
            a=HocSinh.ThongTin["MaSV"][i]
            b=HocSinh.ThongTin["HoTen"][i]
            c=HocSinh.ThongTin["DiemCoSo"][i]
            d=HocSinh.ThongTin["DiemChuyenNganh"][i]
            e=HocSinh.ThongTin["DiemCuoiKy"][i]

            #xác định cao nhất
            if e==diemcao:
                hscao["MaSV"].append(a)
                hscao["HoTen"].append(b)
                hscao["DiemCoSo"].append(c)
                hscao["DiemChuyenNganh"].append(d)
                hscao["DiemCuoiKyCaoNhat"].append(e)

            #xác định thấp nhất
            if e==diemthap:
                hsthap["MaSV"].append(a)
                hsthap["HoTen"].append(b)
                hsthap["DiemCoSo"].append(c)
                hsthap["DiemChuyenNganh"].append(d)
                hsthap["DiemCuoiKyThapNhat"].append(e)

        #để phòng trường hợp có 2 người trở lên bằng điểm,
        #ta phải append (thêm) vào danh sách thay vì nhập thẳng attribute vào

        #VD: hscao={"MaSV":[a],"HoTen":[b],"DiemCoSo":[c],"DiemChuyenNganh":[d],"DiemCuoiKyCaoNhat":[e]}
        #    hsthap={"MaSV":[a],"HoTen":[b],"DiemCoSo":[c],"DiemChuyenNganh":[d],"DiemCuoiKyThapNhat":[e]}
        #khi này, danh sách được trả ra sẽ chỉ có 1 thông tin sinh viên và luôn là thông tin cuối cùng rút ra từ lệnh for và đáp ứng điều kiện của if

        #menu chọn xem học sinh điểm cao nhất hoặc thấp nhất
        while True:
            ans=input("[1]: Cao nhat | [2]: Thap nhat | [any]: Thoat | ")
            match ans:
                case "1":
                    print("Cao nhat:\n",pd.DataFrame(hscao))
                case "2":
                    print("Thap nhat:\n",pd.DataFrame(hsthap))
                case _:
                    break



    #Method lập danh sách sinh viên không đạt
    def khongdat():
        khongdat={"MaSV":[],"HoTen":[],"TenMonKhongDat":[],"DiemSoKhongDat":[]}

        #lấy thông tin sinh viên
        for i in range(len(HocSinh.ThongTin["HoTen"])):
            a=HocSinh.ThongTin["MaSV"][i]
            b=HocSinh.ThongTin["HoTen"][i]
            c=HocSinh.ThongTin["DiemCoSo"][i]
            d=HocSinh.ThongTin["DiemChuyenNganh"][i]

            #rớt cả 2 điểm
            if c<4 and d<4:
                khongdat["MaSV"].append(a)
                khongdat["HoTen"].append(b)
                khongdat["TenMonKhongDat"].append("Diem co so & chuyen nganh")
                khongdat["DiemSoKhongDat"].append([c,d])

            #rớt điểm cơ sở
            elif c<4:
                khongdat["MaSV"].append(a)
                khongdat["HoTen"].append(b)
                khongdat["TenMonKhongDat"].append("Diem co so")
                khongdat["DiemSoKhongDat"].append(c)

            #rớt điểm chuyên ngành
            elif d<4:
                khongdat["MaSV"].append(a)
                khongdat["HoTen"].append(b)
                khongdat["TenMonKhongDat"].append("Diem chuyen nganh")
                khongdat["DiemSoKhongDat"].append(d)

        #xét điều kiện nếu không có ai không đạt
        if pd.DataFrame(khongdat).empty:
            return print("Tat ca deu dat")
        else:
            return print("Khong dat:\n",pd.DataFrame(khongdat))



#hàm cho phép nhập thông tin liên tục
def nhaplieu():
    while True:
        a=input("Nhap ma so sinh vien: ")
        #xét mã có bị trùng mã có sẵn hay dạng mặc định không
        for i in range(len(HocSinh.ThongTin["MaSV"])):
            if a=="X" or a==HocSinh.ThongTin["MaSV"][i]:
                return print("Khong hop le")
            
        b=input("Nhap ho ten: ")
        c=float(input("Nhap diem co so: "))
        d=float(input("Nhap diem chuyen nganh: "))
        sv=HocSinh(a,b,c,d)
        sv.them()

        ans=input("[X]: Thoat | Nhap bat ky de tiep tuc | ")
        if ans=="X" or ans=="x":
            break



#hàm truy xuất thông tin liên tục
def truyhoi():
    while True:
        a=input("Nhap ma so sinh vien: ")
        sv=HocSinh(masv=a)
        sv.truyxuat()

        ans=input("[X]: Thoat | Nhap bat ky de tiep tuc | ")
        if ans=="X" or ans=="x":
            break



#hàm cho phép xóa thông tin liên tục
def don():
    while True:
        a=input("Nhap ma so sinh vien: ")
        if a=="X":
            pass
        else:
            sv=HocSinh(masv=a)
            sv.xoa()

        ans=input("[X]: Thoat | Nhap bat ky de tiep tuc | ")
        if ans=="X" or ans=="x":
            break



#hàm cho phép chỉnh liên tục cùng khả năng giữ lại các thông tin không được chỉnh sửa
def doi():
    while True:
        a=input("Nhap ma so sinh vien: ")
        b=str
        c=float
        d=float

        #giữ lại thông tin trường hợp không có sửa
        for i in range(len(HocSinh.ThongTin["MaSV"])):
            if HocSinh.ThongTin["MaSV"][i]==a:
                b=HocSinh.ThongTin["HoTen"][i]
                c=HocSinh.ThongTin["DiemCoSo"][i]
                d=HocSinh.ThongTin["DiemChuyenNganh"][i]

        #vào menu chỉnh sửa
        while True:
            ans=input("[1]: Nhap ho ten | [2]: Nhap diem co so | [3]: Nhap diem chuyen nganh | [X]: Xong | ")
            match ans:
                case "1":
                    b=input("Nhap ho ten: ")
                case "2":
                    c=float(input("Nhap diem co so: "))
                case "3":
                    d=float(input("Nhap diem chuyen nganh: "))
                case "X":
                    break
                case _:
                    pass
            
            sv=HocSinh(a,b,c,d)
            sv.chinhsua()

        ans=input("[X]: Thoat | Nhap bat ky de quay lai chinh sua | ")
        if ans=="X" or ans=="x":
            break



#menu quản lý danh sách (CLI)
def truythemxoasua():
    while True:
        os.system("cls")
        HocSinh.danhsach()
        ans=input("[1]: Tim | [2]: Them | [3]: Xoa | [4]: Chinh sua | [any]: Thoat | ")
        match ans:
            case "1":
                truyhoi()
            case "2":
                nhaplieu()
            case "3":
                don()
            case "4":
                doi()
            case _:
                os.system("cls")
                break


'''
#biến tạo sẵn cho chạy thử nghiệm. Cú pháp: <var>=<Class>(<attribute>)
#Cú pháp cụ thể cho chương trình này: <var>=HocSinh( <MaSV> , <HoTen> , <DiemCoSo> , <DiemChuyenNganh> )
sv1=HocSinh("MS0001","Nguyen Van A",10,9)
sv2=HocSinh("MS0002","Hoang Thi B",3,6)
sv3=HocSinh("MS0003","Vo Tan C",6,3)
#chạy Method trực tiếp lên đối tượng, lấy đối tượng làm arg. Cú pháp: <var>.<Method>()
sv1.them()
sv2.them()
sv3.them()
'''


#menu xem chính (CLI)
def chay_console():
    os.system("cls") #clear màn hình
    while True:
        ans=input("[1]: Xem danh sach | [2]: Hoc sinh co diem cao nhat va thap nhat | [3]: Hoc sinh khong dat | [4]: Quan ly danh sach | [X]: Thoat | ")
        os.system("cls")
        match ans:
            case "1":
                HocSinh.danhsach()
            case "2":
                HocSinh.topbot()
            case "3":
                HocSinh.khongdat()
            case "4":
                truythemxoasua()
            case "X":
                break
            case _:
                print("Khong hop le")



#PHẦN GIAO DIỆN GUI (TKINTER)
#GUI KHÔNG tự tính lại điểm hay tự lọc dữ liệu,
#mà gọi đúng các Method có sẵn của HocSinh rồi hiển thị kết quả chúng in ra



#gọi 1 hàm/Method và lấy lại toàn bộ nội dung nó print() dưới dạng chuỗi
def bat_print(ham,*args):
    bo_dem=io.StringIO()
    with contextlib.redirect_stdout(bo_dem):
        ham(*args)
    return bo_dem.getvalue().strip()



#HocSinh.topbot() có menu input() riêng, GUI tự "trả lời" thay người dùng:
#lua_chon="1" -> cao nhất, "2" -> thấp nhất, sau đó trả lời "thoat" để thoát vòng lặp
def goi_topbot(lua_chon):
    cac_tra_loi=iter([lua_chon,"thoat"])
    input_goc=builtins.input
    builtins.input=lambda prompt="": next(cac_tra_loi)
    try:
        return bat_print(HocSinh.topbot)
    finally:
        builtins.input=input_goc #luôn trả lại input() gốc



#tìm vị trí của mã sinh viên trong danh sách, -1 nếu không có
def tim_vi_tri(masv):
    if masv in HocSinh.ThongTin["MaSV"]:
        return HocSinh.ThongTin["MaSV"].index(masv)
    return -1



#đổi chuỗi nhập vào thành điểm số hợp lệ (0 - 10), chấp nhận cả dấu phẩy
def doc_diem(chuoi,ten):
    try:
        diem=float(chuoi.strip().replace(",","."))
    except ValueError:
        raise ValueError(f"{ten} phải là một số")
    if not 0<=diem<=10:
        raise ValueError(f"{ten} phải nằm trong khoảng 0 đến 10")
    return diem



#cửa sổ chính của chương trình, thiết lập trong Class GiaoDien kế thừa Class Tk của thư viện tkinter
#Class kế thừa/Class con (Inheritance, Subclass): một Class mang đầy đủ chức năng của Class khác
class GiaoDien(tkinter.Tk):
    #thông tin mới, "Kết quả", cho biết đạt hay không đạt
    COT=("MaSV","HoTen","DiemCoSo","DiemChuyenNganh","DiemCuoiKy","KetQua") #thông tin trong cột
    TIEU_DE=("Mã SV","Họ tên","Điểm cơ sở","Điểm chuyên ngành","Điểm cuối kỳ","Kết quả") #tiêu đề của cột
    MAU={"nen":"#F3F5F8",
         "chinh":"#1F3A5F",
         "rot":"#B03A2E",
         "dat":"#2E7D4F",
         "phu":"#5B6573"}



    def __init__(self):
        super().__init__()
        self.title("Chương trình quản lý học lực sinh viên")
        self.geometry("1120x680")
        self.minsize(940,580)
        self.configure(bg=self.MAU["nen"])
        self.bien={k:tkinter.StringVar() for k in ("masv","hoten","diemcs","diemcn")}
        self.tao_giao_dien()
        self.lam_moi_bang()
        self.ghi("Sử dụng chức năng ở menu bên trái","BẮT ĐẦU")



    #Method dựng giao diện
    def tao_giao_dien(self):
        kieu=ttk.Style(self)
        if "clam" in kieu.theme_names():
            kieu.theme_use("clam")
        kieu.configure(".",background=self.MAU["nen"],font=("Segoe UI",10))
        kieu.configure("TLabelframe.Label",foreground=self.MAU["chinh"],font=("Segoe UI",10,"bold"))
        kieu.configure("TieuDe.TLabel",foreground=self.MAU["chinh"],font=("Segoe UI",16,"bold"))
        kieu.configure("Phu.TLabel",foreground=self.MAU["phu"])
        kieu.configure("Menu.TButton",anchor="w",padding=(10,6))
        kieu.configure("Treeview",rowheight=26,fieldbackground="white")
        kieu.configure("Treeview.Heading",font=("Segoe UI",10,"bold"))

        ttk.Label(self,text="Chương trình quản lý học lực sinh viên",style="TieuDe.TLabel").pack(anchor="w",padx=12,pady=(10,0))
        ttk.Label(self,text="Điểm cuối kỳ = điểm cơ sở × 0.4 + điểm chuyên ngành × 0.6   |   Không đạt khi có điểm nào nhỏ hơn 4",
                  style="Phu.TLabel").pack(anchor="w",padx=12,pady=(0,6))
        ttk.Label(self,text="Lưu ý: Mã sinh viên nên là một mã độc nhất",
                  style="Phu.TLabel").pack(anchor="w",padx=12,pady=(0,6))        

        self.trang_thai=ttk.Label(self,anchor="w",relief="sunken",padding=(8,2))
        self.trang_thai.pack(side="bottom",fill="x")

        than=ttk.Frame(self,padding=(12,4,12,10))
        than.pack(fill="both",expand=True)
        trai=ttk.Frame(than)
        trai.pack(side="left",fill="y",padx=(0,12))
        phai=ttk.Frame(than)
        phai.pack(side="left",fill="both",expand=True)

        #khung nhập thông tin
        khung_form=ttk.LabelFrame(trai,text="Thông tin sinh viên",padding=10)
        khung_form.pack(fill="x")
        cac_o=[("Mã sinh viên","masv"),("Họ tên","hoten"),("Điểm cơ sở","diemcs"),("Điểm chuyên ngành","diemcn")]
        for hang,(chu,khoa) in enumerate(cac_o):
            ttk.Label(khung_form,text=chu).grid(row=hang,column=0,sticky="w",pady=4)
            ttk.Entry(khung_form,textvariable=self.bien[khoa],width=26).grid(row=hang,column=1,pady=4,padx=(8,0))
        khung_nut=ttk.Frame(khung_form)
        khung_nut.grid(row=4,column=0,columnspan=2,pady=(10,0),sticky="ew")
        cac_nut=[("Thêm",self.them_sv),("Lưu chỉnh sửa",self.sua_sv),("Xóa",self.xoa_sv),
                 ("Tìm theo mã",self.tim_sv),("Nhập lại",self.xoa_form)]
        for i,(chu,lenh) in enumerate(cac_nut):
            ttk.Button(khung_nut,text=chu,command=lenh).grid(row=i//2,column=i%2,padx=2,pady=2,sticky="ew")
        khung_nut.columnconfigure((0,1),weight=1)

        #khung menu chức năng theo đề tài
        khung_menu=ttk.LabelFrame(trai,text="Menu chức năng",padding=10)
        khung_menu.pack(fill="x",pady=12)
        cac_chuc_nang=[("1. Danh sách và điểm cuối kỳ",self.menu_danhsach),
                       ("2. Sinh viên điểm cuối kỳ cao nhất",self.menu_caonhat),
                       ("3. Sinh viên điểm cuối kỳ thấp nhất",self.menu_thapnhat),
                       ("4. Sinh viên không đạt yêu cầu",self.menu_khongdat)]
        for chu,lenh in cac_chuc_nang:
            ttk.Button(khung_menu,text=chu,command=lenh,style="Menu.TButton").pack(fill="x",pady=3)

        #bảng danh sách sinh viên
        khung_bang=ttk.LabelFrame(phai,text="Danh sách sinh viên",padding=6)
        khung_bang.pack(fill="both",expand=True)
        self.bang=ttk.Treeview(khung_bang,columns=self.COT,show="headings",height=9,selectmode="browse")
        for cot,td in zip(self.COT,self.TIEU_DE):
            self.bang.heading(cot,text=td)
            self.bang.column(cot,width=210 if cot=="HoTen" else 105,anchor="w" if cot=="HoTen" else "center")
        cuon_bang=ttk.Scrollbar(khung_bang,orient="vertical",command=self.bang.yview)
        self.bang.configure(yscrollcommand=cuon_bang.set)
        self.bang.pack(side="left",fill="both",expand=True)
        cuon_bang.pack(side="right",fill="y")
        self.bang.tag_configure("khongdat",foreground=self.MAU["rot"])
        self.bang.tag_configure("dat",foreground=self.MAU["dat"])
        self.bang.bind("<<TreeviewSelect>>",self.chon_dong)

        #khung kết quả: hiển thị đúng nội dung các Method gốc in ra
        khung_kq=ttk.LabelFrame(phai,text="Kết quả",padding=6)
        khung_kq.pack(fill="both",expand=True,pady=(12,0))
        self.man_hinh=tkinter.Text(khung_kq,height=12,font=("Consolas",10),wrap="none",state="disabled",
                                   bg="white",fg="#1C2430",relief="flat",padx=8,pady=6)
        cuon_doc=ttk.Scrollbar(khung_kq,orient="vertical",command=self.man_hinh.yview)
        cuon_ngang=ttk.Scrollbar(khung_kq,orient="horizontal",command=self.man_hinh.xview)
        self.man_hinh.configure(yscrollcommand=cuon_doc.set,xscrollcommand=cuon_ngang.set)
        self.man_hinh.grid(row=0,column=0,sticky="nsew")
        cuon_doc.grid(row=0,column=1,sticky="ns")
        cuon_ngang.grid(row=1,column=0,sticky="ew")
        ttk.Button(khung_kq,text="Xóa kết quả",command=self.xoa_man_hinh).grid(row=2,column=0,columnspan=2,sticky="e",pady=(6,0))
        khung_kq.rowconfigure(0,weight=1)
        khung_kq.columnconfigure(0,weight=1)



    def ghi(self,noi_dung,tieu_de=None):
        self.man_hinh.configure(state="normal")
        if tieu_de:
            self.man_hinh.insert("end",f"===== {tieu_de} =====\n")
        self.man_hinh.insert("end",noi_dung+"\n\n")
        self.man_hinh.see("end")
        self.man_hinh.configure(state="disabled")



    #Method xóa màn hình kết quả cho nút "Xóa kết quả"
    def xoa_man_hinh(self):
        self.man_hinh.configure(state="normal")
        self.man_hinh.delete("1.0","end")
        self.man_hinh.configure(state="disabled")



    #Method hiển thị thông tin ở footer cửa sổ, gồm tổng số sinh viên và số không đạt
    def lam_moi_bang(self,chon=None):
        self.bang.delete(*self.bang.get_children())
        tt=HocSinh.ThongTin
        so_rot=0
        for i in range(len(tt["MaSV"])):
            dat=tt["DiemCoSo"][i]>=4 and tt["DiemChuyenNganh"][i]>=4
            so_rot+=0 if dat else 1
            self.bang.insert("","end",iid=tt["MaSV"][i],tags=("dat" if dat else "khongdat",),
                             values=(tt["MaSV"][i],tt["HoTen"][i],tt["DiemCoSo"][i],tt["DiemChuyenNganh"][i],
                                     round(tt["DiemCuoiKy"][i],2),"Đạt" if dat else "Không đạt"))
        if chon in self.bang.get_children():
            self.bang.selection_set(chon)
            self.bang.see(chon)
        self.trang_thai.configure(text=f"Tổng số sinh viên: {len(tt['MaSV'])}   |   Không đạt: {so_rot}")



    def chon_dong(self,event=None):
        chon=self.bang.selection()
        if not chon:
            return
        i=tim_vi_tri(chon[0])
        if i<0:
            return
        tt=HocSinh.ThongTin
        self.bien["masv"].set(tt["MaSV"][i])
        self.bien["hoten"].set(tt["HoTen"][i])
        self.bien["diemcs"].set(str(tt["DiemCoSo"][i]))
        self.bien["diemcn"].set(str(tt["DiemChuyenNganh"][i]))



    #Method trả form nhập thông tin về trạng thái trống
    def xoa_form(self):
        for bien in self.bien.values():
            bien.set("")
        self.bang.selection_remove(self.bang.selection())



    def doc_form(self):
        masv=self.bien["masv"].get().strip()
        hoten=self.bien["hoten"].get().strip()
        if not masv:
            raise ValueError("Chưa nhập mã sinh viên")
        if masv=="X":
            raise ValueError('Mã "X" là giá trị mặc định của chương trình, hãy dùng mã khác')
        if not hoten:
            raise ValueError("Chưa nhập họ tên")
        diemcs=doc_diem(self.bien["diemcs"].get(),"Điểm cơ sở")
        diemcn=doc_diem(self.bien["diemcn"].get(),"Điểm chuyên ngành")
        return masv,hoten,diemcs,diemcn



    #Bộ Method thêm / sửa / xóa / tìm cho GUI (gọi Method gốc của CLI)
    #Method thêm
    def them_sv(self):
        try:
            masv,hoten,diemcs,diemcn=self.doc_form()
        except ValueError as loi:
            return messagebox.showwarning("Chưa thể thêm",str(loi))
        if tim_vi_tri(masv)>=0:
            return messagebox.showwarning("Chưa thể thêm",f"Mã {masv} đã có trong danh sách")
        ket_qua=bat_print(HocSinh(masv,hoten,diemcs,diemcn).them)
        if ket_qua: #them() chỉ in ra khi không hợp lệ
            return messagebox.showwarning("Chưa thể thêm",ket_qua)
        self.lam_moi_bang(chon=masv)
        self.ghi(f"Đã thêm sinh viên {masv} - {hoten}","THÊM")



    #Method sửa
    def sua_sv(self):
        try:
            masv,hoten,diemcs,diemcn=self.doc_form()
        except ValueError as loi:
            return messagebox.showwarning("Chưa thể lưu",str(loi))
        if tim_vi_tri(masv)<0:
            return messagebox.showwarning("Chưa thể lưu",f"Không có sinh viên mang mã {masv}.\nMã sinh viên không sửa được, hãy chọn sinh viên trong bảng.")
        ket_qua=bat_print(HocSinh(masv,hoten,diemcs,diemcn).chinhsua)
        self.lam_moi_bang(chon=masv)
        self.ghi(ket_qua,f"ĐÃ CHỈNH SỬA {masv}")



    #Method xóa
    def xoa_sv(self):
        masv=self.bien["masv"].get().strip()
        if not masv:
            return messagebox.showwarning("Chưa thể xóa","Hãy chọn một sinh viên trong bảng hoặc nhập mã sinh viên")
        i=tim_vi_tri(masv)
        if i<0:
            return messagebox.showwarning("Chưa thể xóa",f"Không có sinh viên mang mã {masv}")
        if not messagebox.askyesno("Xác nhận xóa",f"Xóa sinh viên {masv} - {HocSinh.ThongTin['HoTen'][i]}?\nThao tác này không hoàn tác được."):
            return
        ket_qua=bat_print(HocSinh(masv=masv).xoa)
        self.xoa_form()
        self.lam_moi_bang()
        self.ghi(f"{ket_qua}: {masv}","XÓA")



    #Method tìm
    def tim_sv(self):
        masv=self.bien["masv"].get().strip()
        if not masv:
            return messagebox.showwarning("Chưa thể tìm","Hãy nhập mã sinh viên cần tìm")
        if not HocSinh.ThongTin["MaSV"]: #truyxuat() không in gì khi danh sách rỗng
            ket_qua="Khong co thong tin"
        else:
            ket_qua=bat_print(HocSinh(masv=masv).truyxuat)
        self.ghi(ket_qua,f"TÌM {masv}")
        if tim_vi_tri(masv)>=0:
            self.bang.selection_set(masv)
            self.bang.see(masv)



    #Bộ Method menu chức năng theo đề tài (gọi Method gốc)
    def menu_danhsach(self):
        self.ghi(bat_print(HocSinh.danhsach),"1. DANH SÁCH SINH VIÊN VÀ ĐIỂM CUỐI KỲ")

    def menu_caonhat(self):
        self.ghi(goi_topbot("1"),"2. ĐIỂM CUỐI KỲ CAO NHẤT")

    def menu_thapnhat(self):
        self.ghi(goi_topbot("2"),"3. ĐIỂM CUỐI KỲ THẤP NHẤT")

    def menu_khongdat(self):
        self.ghi(bat_print(HocSinh.khongdat),"4. DANH SÁCH SINH VIÊN KHÔNG ĐẠT")



#điểm khởi chạy: mặc định mở GUI, thêm tham số --console để chạy bản console gốc
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--console":
        chay_console()
    else:
        ung_dung=GiaoDien()
        ung_dung.mainloop()
