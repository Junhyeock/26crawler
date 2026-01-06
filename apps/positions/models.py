from __future__ import annotations

from django.db import models

from apps.core.models import TimeStampedModel


class JobLevel(TimeStampedModel):
    code = models.CharField(
        max_length=20,
        unique=True,
        help_text="JUNIOR, MIDDLE, SENIOR",
    )

    class Meta:
        verbose_name = "경력 레벨"
        verbose_name_plural = "경력 레벨"
        ordering = ["code"]

    def __str__(self) -> str:
        return self.code


class Position(TimeStampedModel):
    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="positions",
    )

    title = models.CharField(
        max_length=255,
        help_text="직무/포지션명",
    )

    # 대표 경력 (단일)
    job_level_primary = models.CharField(
        max_length=20,
        help_text="IRRELEVANT, JUNIOR, MIDDLE, SENIOR",
    )

    started_at = models.DateField(help_text="공고 시작일")
    ended_at = models.DateField(help_text="공고 종료일")

    status_code = models.CharField(
        max_length=50,
        help_text="HIRING, CLOSED 등",
    )
    status_name = models.CharField(
        max_length=50,
        help_text="모집 중, 마감",
    )

    join_reward = models.IntegerField(
        default=0,
        help_text="입사 보상금",
    )

    url = models.URLField(
        blank=True,
        help_text="채용 공고 URL",
    )

    # 다중 경력 (M:N)
    job_levels = models.ManyToManyField(
        JobLevel,
        through="PositionJobLevel",
        related_name="positions",
    )

    # 요구 스킬 (M:N)
    skills = models.ManyToManyField(
        "skills.Skill",
        through="PositionSkill",
        related_name="positions",
    )

    class Meta:
        verbose_name = "직무/직책"
        verbose_name_plural = "직무/직책"
        ordering = ["-started_at"]

    def __str__(self) -> str:
        return self.title


class PositionJobLevel(TimeStampedModel):

    position = models.ForeignKey(
        Position,
        on_delete=models.CASCADE,
    )
    job_level = models.ForeignKey(
        JobLevel,
        on_delete=models.CASCADE,
    )

    class Meta:
        verbose_name = "포지션-경력"
        verbose_name_plural = "포지션-경력"
        unique_together = ("position", "job_level")

    def __str__(self) -> str:
        return f"{self.position} - {self.job_level}"


class PositionSkill(TimeStampedModel):
    position = models.ForeignKey(
        Position,
        on_delete=models.CASCADE,
    )
    skill = models.ForeignKey(
        "skills.Skill",
        on_delete=models.CASCADE,
    )

    class Meta:
        verbose_name = "포지션-스킬"
        verbose_name_plural = "포지션-스킬"
        unique_together = ("position", "skill")

    def __str__(self) -> str:
        return f"{self.position} - {self.skill}"
