from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task

class Userserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password']
        extra_kwargs = {
            'password': {'write_only': True} # لإخفاء كلمة المرور وعدم إرجاعها في الـ Response حمايةً للمستخدم
        }

    # نقوم بتعديل دالة الإنشاء الافتراضية
    def create(self, validated_data):
        # الدالة create_user تقوم بتشفير كلمة المرور تلقائياً قبل الحفظ في MySQL
        return User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )

class taskserializer(serializers.ModelSerializer):
    class Meta:
        model =Task
        fields='__all__'
        read_only_fields=["author"]