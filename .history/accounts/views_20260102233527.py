from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
from .models import BMIRecord
from .serializers import BMIRecordSerializer
@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"})
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def calculate_bmi(request):
    try:
        height = float(request.data.get('height'))
        weight = float(request.data.get('weight'))
        age = int(request.data.get('age'))
    except (TypeError, ValueError):
        return Response({"error": "Invalid input"}, status=400)

    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)

    if bmi < 18.5:
        status = "Underweight"
    elif bmi < 25:
        status = "Normal"
    elif bmi < 30:
        status = "Overweight"
    else:
        status = "Obese"

    record = BMIRecord.objects.create(
        user=request.user,
        height=height,
        weight=weight,
        age=age,
        bmi=bmi,
        status=status
    )

    serializer = BMIRecordSerializer(record)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_bmi_history(request):
    records = BMIRecord.objects.filter(user=request.user).order_by('-created_at')
    serializer = BMIRecordSerializer(records, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    user = request.user
    old_password = request.data.get('old_password')
    new_password = request.data.get('new_password')

    if not user.check_password(old_password):
        return Response({"error": "Old password is incorrect"}, status=400)

    user.set_password(new_password)
    user.save()
    return Response({"message": "Password changed successfully"})