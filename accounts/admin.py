from django.contrib import admin
from .models import Account, UserProfile
from django.utils.html import format_html


class AccountAdmin(admin.ModelAdmin):
  list_display = ('email', 'first_name', 'last_name', 'last_login', 'created_at', 'is_active')
  list_display_links = ('email', 'first_name')
  readonly_fields =  ('created_at', 'last_login', 'password')
  ordering = ['-created_at']

  filter_horizontal = ()
  list_filter = ()
  fieldsets = ()

class UserProfileAdmin(admin.ModelAdmin):
  def thumbnail(self, object):
    if object.profile_picture:
      return format_html('<img src="{}" width="30" style="border-radius: 50%;">', object.profile_picture.url)
    return "-"
  thumbnail.short_description = "User Profile Picture"
  list_display = ('thumbnail' ,'user', 'city', 'state', 'country')

admin.site.register(Account, AccountAdmin)
admin.site.register(UserProfile, UserProfileAdmin)
