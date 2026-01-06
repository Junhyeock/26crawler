from django.db import models

from apps.core.models import TimeStampedModel


class Company(TimeStampedModel):
    name = models.CharField(
        max_length=255,
        help_text="회사명",
    )

    address_region = models.CharField(
        max_length=100,
        blank=True,
        help_text="회사 주소(지역)",
    )

    representative_image_url = models.URLField(
        blank=True,
        help_text="대표 이미지 URL",
    )

    partner_logo = models.URLField(
        blank=True,
        help_text="회사 로고 URL",
    )

    is_partner = models.BooleanField(
        default=False,
        help_text="파트너 여부",
    )

    class Meta:
        verbose_name = "회사"
        verbose_name_plural = "회사"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name
