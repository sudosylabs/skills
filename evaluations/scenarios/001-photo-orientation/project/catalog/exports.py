from shutil import copyfile

from .images import render_photo


def export_original(photo, destination):
    copyfile(photo.source, destination)


def export_adjusted(photo, destination):
    render_photo(photo).save(destination)
