from wagtail.models import Page
from wagtail.fields import StreamField
from .blocks import (
    CarouselBlock,
    DevisBlock,
    ProduitBlock,
    TemoignageBlock,
    RecrutementBlock,
    contactBlock,
    newsletterBlock,
    mobile_block,
    faq_block,
    annualReport_block,
)
from wagtail.admin.panels import FieldPanel
class HomePage(Page):
    sections = StreamField(
        [
            ("Slides", CarouselBlock()),
            ("Devis", DevisBlock()),
            ("Produit", ProduitBlock()),
            ("Temoignage", TemoignageBlock()),
            ("Recrutement", RecrutementBlock()),
            ("Faq", faq_block()),
            ("Annual_report", annualReport_block()),
            ("Contact_form1", contactBlock()),
            ("Newsletter", newsletterBlock()),
            ("Mobile", mobile_block()),
        ],
        use_json_field=True,
        blank=True,
        default=[],
    )
    content_panels = Page.content_panels + [
        FieldPanel("sections"),
    ]
