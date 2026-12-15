from django.db import models

class News(models.Model):
    title = models.CharField('Назва новини', max_length=50)
    announcement = models.CharField('Анонс', max_length=250)
    content = models.TextField('Новина')
    date = models.DateTimeField('Дата аублікації', auto_now_add=True)

    class Meta:
        verbose_name = 'Новина'
        verbose_name_plural = 'Новини'
        ordering = ['-date']

    def __str__(self):
        return self.title