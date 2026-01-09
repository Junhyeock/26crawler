from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404

from apps.positions.models import Position
from apps.positions.serializers.position import PositionSerializer


class PositionDetailAPIView(APIView):
	def get(self, request, position_id):
		position = get_object_or_404(Position, id=position_id)
		serializer = PositionSerializer(position)
		return Response(serializer.data, status=status.HTTP_200_OK)