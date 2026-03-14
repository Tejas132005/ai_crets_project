from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Course
from .serializers import CourseSerializer


product_id_param = openapi.Parameter(
    'product_id', openapi.IN_QUERY,
    description="Filter courses by product ID (via ProductCourseMapping).",
    type=openapi.TYPE_INTEGER,
    required=False,
)


class CourseListCreateView(APIView):
    """
    GET  /api/courses/  — List all courses (optionally filter by product_id)
    POST /api/courses/  — Create a new course
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all courses. Optionally filter by product_id via mapping.",
        operation_summary="List Courses",
        tags=['Courses'],
        manual_parameters=[product_id_param],
        responses={200: CourseSerializer(many=True)},
    )
    def get(self, request):
        product_id = request.query_params.get('product_id')
        courses = Course.objects.all()
        if product_id:
            from product_course_mapping.models import ProductCourseMapping
            course_ids = ProductCourseMapping.objects.filter(
                product_id=product_id, is_active=True
            ).values_list('course_id', flat=True)
            courses = courses.filter(id__in=course_ids)
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new course.",
        operation_summary="Create Course",
        tags=['Courses'],
        request_body=CourseSerializer,
        responses={
            201: CourseSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseDetailView(APIView):
    """
    GET    /api/courses/{id}/  — Retrieve a course
    PUT    /api/courses/{id}/  — Full update a course
    PATCH  /api/courses/{id}/  — Partial update a course
    DELETE /api/courses/{id}/  — Delete a course
    """

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific course by ID.",
        operation_summary="Get Course",
        tags=['Courses'],
        responses={
            200: CourseSerializer,
            404: openapi.Response(description="Course not found"),
        },
    )
    def get(self, request, pk):
        course = self.get_object(pk)
        if course is None:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a course by ID.",
        operation_summary="Update Course",
        tags=['Courses'],
        request_body=CourseSerializer,
        responses={
            200: CourseSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Course not found"),
        },
    )
    def put(self, request, pk):
        course = self.get_object(pk)
        if course is None:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a course by ID.",
        operation_summary="Partial Update Course",
        tags=['Courses'],
        request_body=CourseSerializer,
        responses={
            200: CourseSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Course not found"),
        },
    )
    def patch(self, request, pk):
        course = self.get_object(pk)
        if course is None:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course by ID.",
        operation_summary="Delete Course",
        tags=['Courses'],
        responses={
            204: openapi.Response(description="Course deleted successfully"),
            404: openapi.Response(description="Course not found"),
        },
    )
    def delete(self, request, pk):
        course = self.get_object(pk)
        if course is None:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        course.delete()
        return Response({"detail": "Course deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
