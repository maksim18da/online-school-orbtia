from django.db import models

class Contact(models.Model):
    surname = models.CharField('Фамилия', max_length=20)
    name = models.CharField('Имя', max_length=20)
    phone_number = models.CharField('Телефон', max_length=20)
    messenger = models.CharField('Контактный мессенджер', max_length=20)

    def __str__(self):
        return f"Контакт от {self.name} {self.surname}"

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'