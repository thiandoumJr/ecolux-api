from django.contrib.auth.models import BaseUserManager
        

class CustomUserManager(BaseUserManager):
    def create_user(self, **extra_fields):
        if 'tel' in extra_fields:
            extra_fields['tel'] = extra_fields['tel'].replace(' ', '')
            #raise ("The Phone number must be set")
        if 'indicatif' in extra_fields:
            extra_fields['indicatif'] = extra_fields['indicatif'].replace(' ','')
           # raise ("The indicatif must be set")
        
        user = self.model(**extra_fields)
        user.set_password(extra_fields['password'])
        user.save()
        return user
    
    def create_superuser(self, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ("Superuser must have is_superuser=True.")
        return self.create_user(**extra_fields)
