from django.db import models
from modelcluster.models import ClusterableModel
from wagtail.admin.panels import (
    FieldPanel,
    MultiFieldPanel,InlinePanel,FieldRowPanel
)
from wagtail.contrib.settings.models import (
    BaseGenericSetting,
    register_setting,
)
from wagtail.snippets.models import register_snippet
from wagtail.models import Page,Orderable,TranslatableMixin
from wagtail.fields import RichTextField
from wagtail_localize.fields import TranslatableField, SynchronizedField
from wagtail.fields import StreamField
from .blocks import *
from modeltranslation.translator import TranslationOptions
from wagtail.contrib.forms.models import (AbstractForm, AbstractFormField, FormSubmission,    FormBuilder,FORM_FIELD_CHOICES)
from django.core.exceptions import ValidationError
from modelcluster.fields import ParentalKey
import re
from django import forms
from django.db.models import Q
from django.shortcuts import render
from django.core.files.storage import default_storage



@register_setting(icon="warning")
class loi_18_07_consentement(BaseGenericSetting):
    active = models.BooleanField(default=True)
    cookie_age = models.IntegerField(null=True ,help_text="En seconds")
    title =models.CharField(max_length=100,null=True)
    text  = RichTextField()
    read_button_text = models.CharField(max_length=100)
    decline_button_text = models.CharField(max_length=100,null=True)
    privacy_policy_title = models.CharField(max_length=50,null=True)
    privacy_policy_page= models.ForeignKey(
        'wagtailcore.Page',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
    )
    panels = [
        
        MultiFieldPanel(
            [
               FieldPanel("active"),
                FieldPanel("cookie_age"),
            ],"general"),
        MultiFieldPanel(
            [ 
             FieldRowPanel([FieldPanel("privacy_policy_title_fr"),FieldPanel("privacy_policy_title_en"),FieldPanel("privacy_policy_title_ar"),]),
             FieldRowPanel([FieldPanel("privacy_policy_page_fr"),FieldPanel("privacy_policy_page_en"),FieldPanel("privacy_policy_page_ar"),]),
            ],"politique de confidentialité lien"),
        MultiFieldPanel(
                    [
                    FieldRowPanel([FieldPanel("title_fr"),
                    FieldPanel("title_en"),
                    FieldPanel("title_ar"),])
                    ],
                    "Title",
                ),
        MultiFieldPanel(
            [
                FieldPanel("text_fr"),
                FieldPanel("text_en"),
                FieldPanel("text_ar"),
            ],"Text"),
        MultiFieldPanel(
            [
                FieldRowPanel([ FieldPanel("read_button_text_fr"),
                FieldPanel("read_button_text_en"),
                FieldPanel("read_button_text_ar"),])
            ],"Read button text"),
        MultiFieldPanel(
            [
                FieldRowPanel([ FieldPanel("decline_button_text_fr"),
                FieldPanel("decline_button_text_en"),
                FieldPanel("decline_button_text_ar"),])
            ],"Decline button text"),
    ]
    class Meta:
        verbose_name ="Consentement 18-07"




@register_setting(icon="collapse-up")
class top_navbar(BaseGenericSetting):
    logo = StreamField([("Logo",logoBlock()),],use_json_field=True,blank=True,default=[])
    links = StreamField([
                        ("link",LinkBlock()),
                        ("dropdown",DropdownBlock()),
                       ],use_json_field=True,blank=True,default=[])
    cta_button  = StreamField(
        [("cta", LinkBlock())],
        max_num=1,      
        min_num=1,      
        use_json_field=True,
        blank=False,default=[]
    )
    panels = [
        MultiFieldPanel(
            [
                FieldPanel("logo"),
                FieldPanel("links"),
                FieldPanel("cta_button"),
            ],
            "Top menu",
        )
        ]


@register_setting(icon="collapse-down")
class preFooter(BaseGenericSetting):
    title_fr = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255,null=True)
    title_ar = models.CharField(max_length=255,null=True)
    buttons = StreamField([("links",LinkBlock()),],use_json_field=True,blank=True,default=[])
    panels = [
                MultiFieldPanel(
                    [
                        FieldPanel("title_fr"),
                        FieldPanel("title_en"),
                        FieldPanel("title_ar"),
                        FieldPanel("buttons"),
                    ],
                    "Pre footer",
                )
            ]


@register_setting(icon="collapse-down")
class footer(BaseGenericSetting):
    logo_fr = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )
    logo_en=models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )
    logo_ar=models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )
    text_fr = RichTextField(null=True)
    text_en = RichTextField(null=True)
    text_ar = RichTextField(null=True)
    links = StreamField([("links",LinksBlock()),],use_json_field=True,blank=True,default=[])
    copyrights_fr = RichTextField(null=True,)
    copyrights_en = RichTextField(null=True,)
    copyrights_ar = RichTextField(null=True,)
    copyright_thumbnails = StreamField([("images",thumbnailBlock()),],use_json_field=True,blank=True,default=[])
    panels = [
            MultiFieldPanel(
                [
                     MultiFieldPanel([FieldRowPanel([FieldPanel("logo_fr"),FieldPanel('logo_en'),FieldPanel('logo_ar'),
                                                        ]),],"Logo"),
                     MultiFieldPanel([FieldRowPanel([FieldPanel("text_fr"),FieldPanel('text_en'),FieldPanel('text_ar'),
                                                        ]),],"Text"),
                    FieldPanel("links"),
                     MultiFieldPanel([FieldRowPanel([FieldPanel("copyrights_fr"),FieldPanel('copyrights_en'),FieldPanel('copyrights_ar'),
                                                        ]),],"Text"),
                    FieldPanel("copyright_thumbnails"),
                ],
                "Footer",
            )
        ]

@register_setting(icon="info-circle-fill")
class contactstInfos(BaseGenericSetting):    
    map_loaction = models.CharField(max_length=500) 
    social_medias = StreamField([
        ('socialmediablock',SocialMediaBlock())
        ])
    adresse = models.CharField(max_length=150)
    numero_telephone = models.CharField(max_length=15)
    email = models.CharField(max_length=50) 
    
    panels = [
                MultiFieldPanel(
                    [
                        FieldPanel("map_loaction"),
                        MultiFieldPanel(
                                    [
                                         FieldRowPanel([
                                        FieldPanel("adresse_fr"),
                                        FieldPanel('adresse_en'),
                                        FieldPanel('adresse_ar'),
                                    ]),],""),
                        FieldPanel("numero_telephone"),
                        FieldPanel("email"),
                        FieldPanel("social_medias"),
                    ],
                    "contactstInfos",
                )
            ]


class AgenceContact(Orderable):
    page = ParentalKey('Agence', on_delete=models.CASCADE, related_name='contacts')
    contact_type = models.CharField(max_length=50, choices=[
        ('email', 'Email'),
        ('fax', 'FAX'),
        ('fix', 'FIX'),
        ('mobile', 'Mobile'),
    ])
    value = models.CharField(max_length=255)

    panels = [
        FieldPanel('contact_type'),
        FieldPanel('value'),
    ]   
@register_snippet
class Wilaya(ClusterableModel):
    active=models.BooleanField(null=True,default=True)
    nom = models.CharField(max_length=255,null=True)
    code = models.CharField(max_length=5,unique=True)
    
    panels = [
        FieldPanel('active'),
         MultiFieldPanel(
                    [
                        FieldPanel('nom_fr'),
                        FieldPanel('nom_en'),
                        FieldPanel('nom_ar'),
                    ],"Nom"),
        FieldPanel('code'),
    ]

    def __str__(self):
        return self.nom
    class Meta:
        verbose_name="Wilaya"
        verbose_name_plural="Wilayas"

@register_snippet
class Commune(ClusterableModel,TranslatableMixin):
    active = models.BooleanField(null=True)
    code =  models.CharField(max_length=255)
    nom = models.CharField(max_length=255)
    wilaya  = models.ForeignKey('Wilaya', on_delete=models.CASCADE)
    panels = [
        FieldPanel('active'),
        FieldPanel('nom'),
        FieldPanel('code'),
        FieldPanel('wilaya'),    
    ]
    translatable_fields = [
        SynchronizedField("code"),
        TranslatableField("nom"),
    ]
    def __str__(self):
        return self.nom
    class Meta(TranslatableMixin.Meta):
        verbose_name="Commune"
        verbose_name_plural="Communes"


@register_snippet
class Agence(ClusterableModel):
    active = models.BooleanField(null=True,default=True)
    code =  models.CharField(max_length=255)
    nom = models.CharField(max_length=255)
    responsable = models.CharField(max_length=255)
    adresse = models.CharField(max_length=255)
    wilaya  = models.ForeignKey('Wilaya', on_delete=models.CASCADE,null=True)
    localisation = models.CharField(max_length=500)
    panels = [
        FieldPanel('active'),
        FieldPanel('code'),
        MultiFieldPanel(
            [
                 FieldRowPanel([
                FieldPanel('nom_fr'),
                FieldPanel('nom_en'),
                FieldPanel('nom_ar'),
            ]),],"Nom"),
        MultiFieldPanel(
            [ FieldRowPanel([
                FieldPanel('adresse_fr'),
                FieldPanel('adresse_en'),
                FieldPanel('adresse_ar'),
            ]),],"adresse"), 
        MultiFieldPanel(
            [
            FieldRowPanel([
                FieldPanel('responsable_fr'),
                FieldPanel('responsable_en'),
                FieldPanel('responsable_ar'),
            ]),],"responsable"),

        InlinePanel('contacts', label="Agency Contacts"),
        FieldPanel('wilaya'),
        FieldPanel('localisation'),
    ]
    def __str__(self):
        return self.nom +" ["+self.code+"]"
    class Meta:
        verbose_name="Agence"
        verbose_name_plural="Agences"
        
        
class MentionsLegalesPage(Page):
    subtitle = models.CharField(max_length=200)
    sommaire_label = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=("Titre personnalisé du sommaire"),
        help_text=("Laissez vide pour utiliser « Sommaire »."),
    )
    haut_de_page_label = models.CharField(
        max_length=100,
        blank=True,
        verbose_name=("Texte personnalisé « Haut de page »"),
        help_text=("Laissez vide pour utiliser « Haut de page »."),
    )
    text = StreamField([
        ("text_blocks",ParagraphBlock()),
    ])
    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("sommaire_label"),
        FieldPanel("haut_de_page_label"),
        FieldPanel("text"),
    ]
class DocumentsLegalesPage(Page):
    subtitle = models.CharField(max_length=200)
    sections = StreamField(
        [
            ("Document_section", DocumentBlock()),
        ],
        use_json_field=True,
        blank=True,
        default=[],
    )
    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("sections"),
    ]

from wagtail.contrib.forms.views import SubmissionsListView
from django.utils.html import format_html

class RecruitmentSubmissionsListView(SubmissionsListView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.is_export:
            return context
        column_names = [name for name, label in self.form_page.get_data_fields()]
        file_field_names = {
            f.clean_name
            for f in self.form_page.get_form_fields()
            if f.field_type == "file"
        }
        submissions = context[self.context_object_name]
        for submission, row in zip(submissions, context["data_rows"]):
            form_data = submission.get_data()
            for idx, name in enumerate(column_names):
                if name not in file_field_names:
                    continue
                file_path = form_data.get(name)
                if not file_path:
                    continue
                if str(file_path).startswith(("http://", "https://", "/")):
                    file_url = file_path
                else:
                    file_url = default_storage.url(file_path)
                row["fields"][idx] = format_html(
                    '<a href="{}" target="_blank" rel="noopener" class="button button-small button-secondary">'
                    "Download CV</a>",
                    file_url,
                )
        return context





class ChoiceCardBlock(blocks.StructBlock):
    label = blocks.CharBlock(max_length=60, label="Label (also the value that is saved, e.g. Essentiel)")
    image = ImageChooserBlock(required=False, label="Image (e.g. the shield)")
    tone = blocks.ChoiceBlock(
        choices=[
            ("silver", "Silver / gray"),
            ("bronze", "Bronze / amber"),
            ("ruby", "Ruby / red"),
            ("neutral", "Neutral"),
        ],
        default="silver",
        label="Card color",
        help_text="Colors the card. If no image is chosen, silver, bronze and ruby show the drawn shield instead.",
    )


class ImageRadioSelect(forms.RadioSelect):

    def __init__(self, *args, option_extras=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.option_extras = option_extras or {}

    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex=subindex, attrs=attrs)
        option.update(self.option_extras.get(str(value), {}))
        return option




class FormulaireField(TranslatableMixin,AbstractFormField):
    page = ParentalKey("FormulairePage", on_delete=models.CASCADE, related_name="formulaire_fields")
    CUSTOM_FIELD_CHOICES = list(FORM_FIELD_CHOICES) + [
        ("phone", "Phone Number"),
        ("file", "File Upload"),
        ("wilaya", "Wilaya Select"),
        ("image_radio", "Radio cards with images"),
        ("confidentiality", "Confidentiality Check"),
    ]
    field_type = models.CharField(
            verbose_name='field type',
            max_length=16,
            choices=CUSTOM_FIELD_CHOICES,
        )    
    class_div = models.CharField(
        max_length=255,
        blank=True,
        choices={
            "col-span-2": "100%",
            "col-span-1": "50%",
        },
    )
    choice_cards = StreamField(                                
            [("card", ChoiceCardBlock())],
            blank=True,
            default=list,   
            verbose_name="Cards",
            help_text="Only used by the field type 'Radio cards with images'. The order is the display order.",
        )
    panels = AbstractFormField.panels + [
        FieldPanel("class_div"),
        FieldPanel("choice_cards",classname="collapsed"),
    ]



class CustomFormBuilder(FormBuilder):
    def create_phone_field(self, field, options):
        widget = forms.TextInput(attrs={
            "type": "tel",
            "data-field-type": "phone",
        })
        return forms.CharField(widget=widget, **options)

    def create_file_field(self, field, options):
        def validate_resume(uploaded_file):
            valid_mime_types = [
                "application/pdf",
                "application/msword",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ]
            if uploaded_file.content_type not in valid_mime_types:
                raise ValidationError(
                    "Invalid file type. Only PDF and Word documents are permitted."
                )

            if uploaded_file.size > 5 * 1024 * 1024:
                raise ValidationError("File size exceeds the 5MB limit.")

        options["validators"] = list(options.get("validators", [])) + [validate_resume]
        widget = forms.FileInput(attrs={
            "data-field-type": "file",
        })
        return forms.FileField(widget=widget, **options)

    def create_confidentiality_field(self, field, options):
        widget = forms.CheckboxInput(attrs={
            "data-field-type": "confidentiality",
        })
        return forms.BooleanField(widget=widget, **options)

    def create_wilaya_field(self, field, options):
        widget = forms.Select(attrs={
            "data-field-type": "wilaya",
        })
        wilayas = Wilaya.objects.all()
        empty_label = options.get("help_text") or "Select a wilaya"
        options["choices"] = [("", empty_label)] + [(w.nom, str(w)) for w in wilayas]
        return forms.ChoiceField(widget=widget, **options)

    def create_image_radio_field(self, field, options):
        choices, extras = [], {}
        for card in field.choice_cards:
            data = card.value
            label = data["label"]
            choices.append((label, label))
            extras[label] = {"image": data["image"], "tone": data["tone"]}
        options["choices"] = choices
        widget = ImageRadioSelect(
            option_extras=extras,
            attrs={"data-field-type": "imageradioselect"},
        )
        return forms.ChoiceField(widget=widget, **options)

    def get_create_field_function(self, type):
        custom_handlers = {
            "phone": self.create_phone_field,
            "file": self.create_file_field,
            "confidentiality": self.create_confidentiality_field,
            "wilaya": self.create_wilaya_field,
            "image_radio": self.create_image_radio_field,
        }
        create_field_function = custom_handlers.get(
            type, super().get_create_field_function(type)
        )

        def wrapped_create_field_function(field, options):
            created_field = create_field_function(field, options)
            class_div = getattr(field, "class_div", None)
            if class_div:
                created_field.widget.attrs["data-class-div"] = class_div
            return created_field

        return wrapped_create_field_function

from django.utils.translation import get_language

VALIDATION_ERRORS = {
    "phone": {
        "invalid_algerian": {
            "fr": "Veuillez entrer un numéro de téléphone algérien valide (ex: 0550123456 ou +213550123456).",
            "en": "Please enter a valid Algerian phone number (e.g., 0550123456 or +213550123456).",
            "ar": "يرجى إدخال رقم هاتف جزائري صالح (مثل: 0550123456 أو +213550123456)."
        }
    },
    "email": {
        "already_registered": {
            "fr": "Cette adresse e-mail est déjà enregistrée.",
            "en": "This email address has already been registered.",
            "ar": "عنوان البريد الإلكتروني هذا مسجل بالفعل."
        }
    }
}
def get_error_message(field_type, error_key, lang=None):
    lang = (lang or get_language() or "fr").split("-")[0]
    error_dict = VALIDATION_ERRORS.get(field_type, {}).get(error_key, {})
    return error_dict.get(
        lang, error_dict.get("fr", error_dict.get("en", "Une erreur s'est produite."))
    )
class FormulairePage(AbstractForm):
    form_type = models.CharField(
        max_length=50, null=True,
        choices={"Contact": "Contact", "Newsletter": "Newsletter", "Precommande": "Precommande","Recrutement": "Recrutement"},
    )
    form_builder = CustomFormBuilder
    submissions_list_view_class = RecruitmentSubmissionsListView
    subtitle =models.CharField(max_length=100)
    cover_image = models.ForeignKey(
            'wagtailimages.Image',
            null=True,
            blank=True,
            on_delete=models.SET_NULL,
            related_name='+',
            help_text="Image de couverture de la page"
        )
    button_text = models.CharField(max_length=50, null=True)
    thank_you_text = RichTextField(blank=True)
    thankyou_button_text=models.CharField(max_length=60,null=True)
    phone_error_message = models.CharField(
        "message d'erreur numéro de téléphone invalide", max_length=255, blank=True,
        help_text="S'affiche lorsque le numéro de téléphone n'est pas un numéro algérien valide.  "
                  "Laissez vide pour utiliser le texte par défaut.",
    )
    email_exists_error_message = models.CharField(
        "Message indiquant que l’adresse e-mail est déjà enregistrée", max_length=255, blank=True,
        help_text="Formulaires de newsletter uniquement. S’affiche lorsque l’adresse e-mail est déjà enregistrée. "
                  "Laissez vide pour utiliser le texte par défaut.",
    )

    content_panels = AbstractForm.content_panels + [
        FieldPanel('cover_image'),
        FieldPanel("subtitle"),
        FieldPanel("form_type"),
        InlinePanel("formulaire_fields"),
        FieldPanel("button_text"),
        FieldPanel("thank_you_text"),
        FieldPanel("thankyou_button_text"),
        MultiFieldPanel(
            [
                FieldPanel("phone_error_message"),
                FieldPanel("email_exists_error_message"),
            ],
            heading="Error messages",
        ),
    ]

    def serve(self, request, *args, **kwargs):
        current_lang = get_language() or "fr"
        if request.method == "POST":
            form = self.get_form(
                request.POST, request.FILES, page=self, user=request.user
            )
            if form.is_valid():
                form_submission = self.process_form_submission(form)
                if request.headers.get("HX-Request"):
                    return render(
                        request,
                        "base/formulaire_page.html#form",
                        {"self": self, "form": form, "LANGUAGE_CODE": current_lang},
                    )
                return self.render_landing_page(
                    request, form_submission=form_submission, *args, **kwargs
                )
            else:
                if request.headers.get("HX-Request"):
                    return render(
                        request,
                        "base/formulaire_page.html#form",
                        {"self": self, "form": form, "LANGUAGE_CODE": current_lang},
                    )
        if request.method == 'GET':
            form = self.get_form(page=self, user=request.user)
            if request.headers.get('HX-Request'):
                return render(request, "base/formulaire_page.html#form", {
                            'self': self,
                            'form': form,
                })
                                 
            
            
        context = self.get_context(request)
        context["form"] = form
        return render(request, self.get_template(request), context)
    
    def get_form_fields(self):
            return self.formulaire_fields.all()
        
    def get_message(self, field_type, error_key):
        custom = {
            ("phone", "invalid_algerian"): self.phone_error_message,
            ("email", "already_registered"): self.email_exists_error_message,
        }.get((field_type, error_key))
        return custom or get_error_message(
            field_type, error_key, lang=self.locale.language_code
        )
    def email_already_registered(self, value):
        pages = type(self).objects.filter(
            translation_key=self.translation_key
        ).prefetch_related("formulaire_fields")

        query = Q()
        for page in pages:
            for field in page.formulaire_fields.all():
                if field.field_type == "email":
                    query |= Q(**{f"form_data__{field.clean_name}__iexact": value})
        if not query:
            return False
        return FormSubmission.objects.filter(page__in=pages).filter(query).exists()

    def get_form_class(self):
        form_class = super().get_form_class()
        page = self

        fields = list(page.formulaire_fields.all())
        phone_names = [f.clean_name for f in fields if f.field_type == "phone"]
        email_names = [f.clean_name for f in fields if f.field_type == "email"]
        is_newsletter = page.form_type == "Newsletter"
        algeria_regex = re.compile(r"^(\+213|00213|0)[1-9]\d{8}$")
        class UniqueValidatedForm(form_class):
            def clean(self):
                cleaned_data = super().clean()
                for name in phone_names:
                    value = cleaned_data.get(name)
                    if value and not algeria_regex.match(re.sub(r"[\s\-\.\(\)]", "", value)):
                        self.add_error(
                            name,
                            ValidationError(page.get_message("phone", "invalid_algerian")),
                        )

                if is_newsletter:
                    for name in email_names:
                        value = cleaned_data.get(name)
                        if value and page.email_already_registered(value):
                            self.add_error(
                                name,
                                ValidationError(page.get_message("email", "already_registered")),
                            )
                            break

                return cleaned_data

        return UniqueValidatedForm
    
    def process_form_submission(self, form):
    
            for field in self.get_form_fields():
                if field.field_type == 'file':
                    uploaded_file = form.cleaned_data.get(field.clean_name)
                    if uploaded_file and hasattr(uploaded_file, 'name'):
                        saved_path = default_storage.save(
                            f"uploads/resumes/{uploaded_file.name}", 
                            uploaded_file
                        )
                        form.cleaned_data[field.clean_name] = saved_path
    
            return super().process_form_submission(form)    
    
   