from django.shortcuts import render

def index(request):
    return render(request, "index.html")  # แก้ให้ตรงชื่อหน้า

def about(request):
    return render(request, "about.html")  # แก้ให้ตรงชื่อหน้า

def form(request):
    return render(request, "form.html")   # เพิ่มฟังก์ชันสำหรับหน้าฟอร์ม