from rest_framework import serializers
from .models import Univer,Teacher,Student
from rest_framework.exceptions import ValidationError


class UniverSerializer(serializers.Serializer):
    name = serializers.CharField(max_length = 100)
    slug = serializers.SlugField(max_length = 555)

    def validate_name(self):
        name = self.validated_data.get('name')
        if len(name) < 8:
            raise ValidationError('Your Univer name Too short')
        return name
    def create(self, validated_data):
        return  Univer.objects.create(**validated_data)
        
    def update(self, instance, validated_data):
        for attrs , value in validated_data.items():
            setattr(instance,attrs,value)
        instance.save()
        return instance
    def delete(self,validated_data):
        id = validated_data.get('id')
        return Univer.objects.filter(id = id).delete()

        
class TeacherSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    phone = serializers.IntegerField()
    gender = serializers.CharField(max_length = 255)
    univer = UniverSerializer(read_only = True,many=True)
    profession = serializers.CharField(max_length = 255)
    def validate_phone(self):
        phone = self.validated_data.get('phone')
        if len(phone) <7 or len(phone) > 18:
            raise ValidationError('Your phone is invalid')
        return phone
    def create(self, validated_data):
        return Teacher.objects.create(**validated_data)
        
    def update(self, instance, validated_data):
        for attrs , value in validated_data.items():
            setattr(instance,attrs,value)
        instance.save()
        return instance
    def delete(self,validated_data):
        id = validated_data.get('id')
        return Univer.objects.filter(id = id).delete()
    
    
class StudentSerialzer(serializers.ModelSerializer):
    univer = UniverSerializer(read_only=True,many=True)
    class Meta:
        model = Student.objects.all()
        fields = '__all__'
    
