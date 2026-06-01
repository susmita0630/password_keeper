from django.db import models

class Password(models.Model):
    site_name = models.CharField(max_length=100)     # e.g. "Gmail"
    username  = models.CharField(max_length=100)     # e.g. "john@gmail.com"
    password  = models.CharField(max_length=200)     # the password
    notes     = models.TextField(blank=True)         # optional notes
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.site_name