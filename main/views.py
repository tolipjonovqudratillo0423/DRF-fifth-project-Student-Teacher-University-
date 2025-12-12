from django.shortcuts import render,get_object_or_404
from rest_framework import status as error
from rest_framework.decorators import api_view ,APIView
from rest_framework.response import Response

from .models import Student,Teacher,Univer
from .serializers import StudentSerialzer,TeacherSerializer,UniverSerializer
# Create your views here
#<===================================Univer======================================>

@api_view(['GET'])
def univer_get(request):

    model = Univer.objects.all()
    serializer = UniverSerializer(model,many = True)

    return Response(serializer.data)

@api_view(['POST'])
def univer_post(request):

    model = Univer.objects.all()
    serializer = UniverSerializer(data=request.datal)

    if serializer.is_valid():
        serializer.save()

        return Response(serializer.data,status=error.HTTP_201_CREATED)
    
    return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)

@api_view(['PUT'])

def univer_put(request):
    model = Univer.objects.all()
    serializer = UniverSerializer(model,data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(serializer.data,status=error.HTTP_201_CREATED)
    
    return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)

#<===================================Teacher======================================>



class TeacherCreateGet(APIView):

    def get(self,request):
        model = Teacher.objects.all()
        serializer = TeacherSerializer(model,many = True)

        return Response(serializer.data)
    
    def post(self,request):
        model = Teacher.objects.all()
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
class TeacherUpdateDeleteDetail(APIView):
    def put(self,request,id):

        data = get_object_or_404(Teacher,id=id)
        serializer = TeacherSerializer(data, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=error.HTTP_200_OK)
        
        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)
    
    def patch(self,request,id):

        data = get_object_or_404(Teacher,id=id)
        serializer = TeacherSerializer(data, data=request.data,partial = True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=error.HTTP_200_OK)
        
        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)
    
    def delete(self,request,id):

        data = get_object_or_404(Teacher,id=id)
        serializer = TeacherSerializer(data, data=request.data)
        
        if serializer.is_valid():
            serializer.delete()
            return Response(serializer.data,status=error.HTTP_200_OK)
        
        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)
    
#<===================================Student======================================>


class StudentCreateGet(APIView):

    def get(self,request):

        model = Student.objects.all()
        serializer = StudentSerialzer(model,many = True)

        return Response(serializer.data)
    def post(self,request):

        model = Student.objects.all()
        serializer = StudentSerialzer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)
    
class StudentUpdateDelete(APIView):
    def put(self,request,id=id):

        model = get_object_or_404(Student,id=id)
        serializer = StudentSerialzer(model,data=r6equest.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)

    def patch(self,request,id=id):

        model = get_object_or_404(Student,id=id)
        serializer = StudentSerialzer(model,data=request.data,partial = True)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors,status=error.HTTP_406_NOT_ACCEPTABLE)