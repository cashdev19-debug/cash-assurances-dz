from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock


from django.utils.translation import gettext_lazy as _



class FormuleCardBlock(blocks.StructBlock):
    SHIELD_STYLE_CHOICES = [
        ("auto", _("Auto-detect from title")),
        ("silver", _("Silver / Essentiel (Checkmark)")),
        ("gold", _("Gold / Confort (Star Ribbon)")),
        ("crimson", _("Crimson / Premium (Diamond)")),
    ]
    shield_style = blocks.ChoiceBlock(
        choices=SHIELD_STYLE_CHOICES,
        default="auto",
        required=False,
        label=_("Shield style"),
    )
    badge_text = blocks.CharBlock(
        required=False,
        max_length=50,
        label=_("Top badge (e.g. LE PLUS CHOISI)"),
    )
    formula_label = blocks.CharBlock(
        max_length=50,
        label=_("Formula label (e.g. FORMULE N°01)"),
    )
    title = blocks.CharBlock(
        max_length=80,
        label=_("Title (e.g. Essentiel)"),
    )
    discount_value = blocks.CharBlock(
        max_length=20,
        label=_("Discount value (e.g. -50%)"),
    )
    discount_label = blocks.CharBlock(
        default="RÉDUCTION",
        max_length=30,
        label=_("Discount label"),
    )
    summary = blocks.TextBlock(
        required=False,
        label=_("Short summary"),
    )
    highlight_pill = blocks.CharBlock(
        required=False,
        max_length=120,
        label=_("Highlight pill (e.g. 1 contrat Auto + 1 contrat)"),
    )
    description = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link"],
        label=_("Detailed description"),
    )
    is_featured = blocks.BooleanBlock(
        required=False,
        default=False,
        label=_("Highlight as featured card"),
    )

    class Meta:
        icon = "doc-full"
        label = _("Formule Card")

class StructuringProductBlock(blocks.StructBlock):
    number = blocks.CharBlock(
        max_length=10,
        label="Number (e.g. 01)",
    )
    name = blocks.CharBlock(
        max_length=120,
        label="Product name",
    )
    class Meta:
        icon = "tag"
        label = "Structuring Product"


from django.utils.translation import gettext_lazy as _
from wagtail import blocks
from wagtail.blocks import PageChooserBlock


class PackBuilderSectionBlock(blocks.StructBlock):
    title = blocks.CharBlock(
        max_length=200,
        label="Title",
    )
    subtitle = blocks.TextBlock(
        required=False,
        label="Subtitle",
    )
    formulas = blocks.ListBlock(
        FormuleCardBlock(),
        min_num=1,
        max_num=6,
        label="Formulas",
    )
    products_kicker = blocks.CharBlock(
        required=False,
        max_length=100,
        label="Products kicker (e.g. COMPOSEZ VOTRE PACK)",
    )
    products_title = blocks.CharBlock(
        required=False,
        max_length=160,
        label="Products title (e.g. Les produits structurants)",
    )
    structuring_products = blocks.ListBlock(
        StructuringProductBlock(),
        label="Structuring products (numbered grid)",
    )
    complementary_note = blocks.TextBlock(
        required=False,
        label="Complementary note below grid",
    )
    cta_title = blocks.CharBlock(
        required=False,
        max_length=160,
        label="CTA banner title",
    )
    cta_subtitle = blocks.TextBlock(
        required=False,
        label="CTA banner subtitle",
    )
    cta_button_label = blocks.CharBlock(
        required=False,
        max_length=80,
        label="CTA button label (optional)",
    )
    button_url = blocks.PageChooserBlock(
        required=False,
        label="CTA button target page (Form page opens modal, other page opens link)",
    )

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        target_page = value.get("button_url")
        request = context.get("request")

        context["is_form_modal"] = False
        context["form_page"] = None
        context["form"] = None

        if target_page:
            specific_page = target_page.specific
            if request and hasattr(specific_page, "localized"):
                specific_page = specific_page.localized

            # Check whether the chosen page is a FormPage (adjust class check if needed)
            if hasattr(specific_page, "get_form") and specific_page._meta.model_name == "formpage":
                user = getattr(request, "user", None)
                context["is_form_modal"] = True
                context["form_page"] = specific_page
                context["form"] = specific_page.get_form(page=specific_page, user=user)

        return context

    class Meta:
        template = "packs/blocks/pack_builder_section_block.html"
        icon = "layer-group"
        label = "Auto + Multi-Risk Pack Section"
        
        
        

