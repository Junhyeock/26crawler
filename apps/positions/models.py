from __future__ import annotations
from django.db import models
from apps.core.models import TimeStampedModel



class Position(TimeStampedModel):
	company = models.ForeignKey(
		"companies.Company",
		on_delete=models.CASCADE,
		related_name="positions",
	)
	title = models.CharField(max_length=255, help_text="기술명")

	class JobLevel(models.TextChoices):
		IRRELEVANT = "IRRELEVANT", "무관"
		JUNIOR = "JUNIOR", "주니어"
		MIDDLE = "MIDDLE", "미들"
		SENIOR = "SENIOR", "시니어"
	job_level_primary = models.CharField(max_length=25, choices=JobLevel.choices, help_text="경력")
	started_at = models.DateField(help_text="공고 시작일")
	ended_at = models.DateField(help_text="공고 종료일")

	class StatusCode(models.TextChoices):
		HIRING = "HIRING","모집 중"
		CLOSED = "CLOSED", "마감"
	status_code = models.CharField(max_length= 50, choices=StatusCode.choices, help_text="")
	status_name = models.CharField(max_length= 50, help_text="")
	join_reward = models.IntegerField(default=0, help_text="입사 보상금")
	url = models.URLField(blank=True)

	class Meta:
		verbose_name = "직무/직책"
		verbose_name_plural = "직무/직책"
		ordering = ['-started_at']

	def __str__(self) -> str:
		return self.title