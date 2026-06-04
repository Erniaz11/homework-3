from django.db import models

class Settings(models.Model):
    title = models.CharField(max_length=100, verbose_name="название сайта")
    description = models.TextField(verbose_name="описание сайта")
    phone = models.CharField(max_length=20, verbose_name="номер телефона")
    email = models.EmailField(verbose_name="электронная почта")
    logo = models.ImageField(upload_to="logo/", verbose_name="логотип сайта")
    icon = models.ImageField(upload_to="icon/", verbose_name="иконка сайта", blank=True, null=True)
    address = models.CharField(max_length=255, verbose_name="адрес")

    instagram = models.URLField( verbose_name="ссылка на инстаграм", blank=True, null=True)
    telegram = models.URLField(verbose_name="ссылка на телеграм", blank=True, null=True)
    whatsapp = models.URLField(verbose_name="ссылка на ватсап", blank=True, null=True)
    def __str__(self):
        return self.description

    class Meta:
        verbose_name = "настройка"
        verbose_name_plural = "настройки"