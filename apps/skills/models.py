from django.db import models

from apps.core.models import TimeStampedModel


class Skill(TimeStampedModel):
	name = models.CharField(
        max_length=100,
		help_text= "기술명",
		unique=True,
	)

	class Meta:
		verbose_name = "기술"
		verbose_name_plural = "기술"
		ordering = ["name"]

	def __str__(self) -> str:
		return self.name