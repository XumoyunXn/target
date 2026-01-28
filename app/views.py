from rest_framework import generics, status, permissions, filters
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django_filters.rest_framework import DjangoFilterBackend

from .serializers import *
from .models import *



class RegisterView(generics.GenericAPIView):
    serializer_class = RegisterSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "email": user.email,
                "ism": user.ism,
                "username": user.username,
            },
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "message": "Ro'yxatdan muvaffaqiyatli o'tdingiz!"
        }, status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']

        refresh = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "email": user.email,
                "ism": user.ism,
                "username": user.username,
            },
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "message": "Tizimga muvaffaqiyatli kirdingiz!"
        }, status=status.HTTP_200_OK)



class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(egasi=self.request.user)

    def perform_create(self, serializer):
        serializer.save(egasi=self.request.user)


class ProjectDetailView(generics.RetrieveAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(egasi=self.request.user)



class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    filterset_fields = ['holati', 'loyiha', 'ustuvorligi']
    search_fields = ['nomi', 'tavsifi']

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return Task.objects.filter(ijrochi=user).order_by('-id')
        return Task.objects.none()

    def perform_create(self, serializer):
        serializer.save(ijrochi=self.request.user)


class TaskStatusUpdateView(generics.UpdateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(ijrochi=self.request.user)

    def patch(self, request, *args, **kwargs):
        task = self.get_object()
        holati = request.data.get('holati')

        if not holati:
            return Response(
                {"error": "holati maydoni majburiy"},
                status=status.HTTP_400_BAD_REQUEST
            )

        task.holati = holati
        task.save()

        return Response(TaskSerializer(task).data)


class TaskDeleteView(generics.DestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(ijrochi=self.request.user)
