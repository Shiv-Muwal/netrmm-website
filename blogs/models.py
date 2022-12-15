from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User
import uuid
from django.urls import reverse
from django.core.exceptions import ValidationError
from ckeditor.fields import RichTextField

def validate_image(image):
    file_size = image.file.size
    limit_kb = 512
    if file_size > limit_kb * 1024:
        raise ValidationError("Max size of file is %s KB" % limit_kb)

# Create your models here.
class Article(models.Model):
    '''
    Holds blog articles
    '''
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    author = models.ForeignKey(User, verbose_name='Author', on_delete=models.SET_NULL, blank=True, null=True)
    title = models.CharField(verbose_name='Title', max_length=100, unique=True)
    content = RichTextField(verbose_name='Content')
    banner = models.ImageField(verbose_name='Banner',upload_to='banners/blogs', default='defaults/blog_default.webp', validators=[validate_image])
    created_at = models.DateTimeField(verbose_name='created_at', auto_now_add=True)
    slug = models.SlugField(verbose_name='slug', null=True, blank=True)
    tags = models.ManyToManyField('Tag', verbose_name='Tags', blank=True)


    published = models.BooleanField(verbose_name='published', default=False)

    def __str__(self):
        return f'{self.title}'

    def url(self):
        self.link = reverse('blogs:article',  kwargs={'slug':self.slug})
        return self.link


    def save(self, *args, **kwargs):
        value = f'{self.title}'
        self.slug = slugify(value, allow_unicode=True)
        super().save(*args, **kwargs)

# Create your models here.
class Tag(models.Model):
    '''
    Holds blog tags
    '''
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(verbose_name='Name', max_length=100, unique=True)
    created_at = models.DateTimeField(verbose_name='created_at', auto_now_add=True)
    slug = models.SlugField(verbose_name='slug', null=True, blank=True)

    def __str__(self):
        return f'{self.name}'

    # def url(self):
    #     self.link = reverse('blogs:article',  kwargs={'slug':self.slug})
    #     return self.link

    def save(self, *args, **kwargs):
        value = f'{self.name}'
        self.slug = slugify(value, allow_unicode=True)
        super().save(*args, **kwargs)
