from rest_framework.views import APIView
from rest_framework.response import responses, Response
from rest_framework import status

from apps.positions.models import Position
from apps.positions.serializers.position import PositionSerializer

class PositionListAPIView(APIView):
	def get(self, request):
		queryset = Position.objects.select_related("company")
		serializer = PositionSerializer(queryset, many=True)
		return Response(serializer.data, status=status.HTTP_200_OK)