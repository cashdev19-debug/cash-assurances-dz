from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page

from .blocks import PackBuilderSectionBlock


class PacksPage(Page):
    body = StreamField(
        [
            ("pack_builder", PackBuilderSectionBlock()),
            ("PrecommandeModalBlock", PackBuilderSectionBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]

