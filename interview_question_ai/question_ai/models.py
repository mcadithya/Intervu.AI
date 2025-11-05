from django.db import models

import uuid

class BaseClass(models.Model):

    uuid = models.UUIDField(default=uuid.uuid4, unique=True)

    class Meta:
        
        abstract = True


class Chat(BaseClass):

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        ordering = ['-created_at']

    def __str__(self):
        
        return self.question[:50]












