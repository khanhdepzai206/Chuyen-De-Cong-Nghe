from django.contrib import admin
from .models import Question, Choice

class ChoiceInline(admin.TabularInline):  # Hiển thị dạng bảng gọn hơn, còn có StackedInline dạng xếp chồng
    model = Choice
    extra = 3  # Mặc định hiển thị 3 ô trống để nhập choice mới

class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),  # Collapse cho ẩn/hiện nhóm này
    ]
    inlines = [ChoiceInline]  # Thêm inline vào đây

admin.site.register(Question, QuestionAdmin)
