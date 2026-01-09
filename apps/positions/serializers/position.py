from rest_framework import serializers

from apps.positions.models import Position


class PositionSerializer(serializers.ModelSerializer):
	class Meta:
		model = Position
		fields = (
			"id",
			"name",
			"job_level_primary",
			"started_at",
			"ended_at",
			"status_code",
		)