from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import UploadedFile
from .forms import FileUploadForm


def upload_file(request):

    if request.method == 'POST':

        form = FileUploadForm(request.POST, request.FILES)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "File uploaded successfully!"
            )

            return redirect('file_list')

    else:

        form = FileUploadForm()

    return render(
        request,
        'uploader/upload.html',
        {'form': form}
    )


def file_list(request):

    files = UploadedFile.objects.all().order_by('-uploaded_at')

    return render(
        request,
        'uploader/file_list.html',
        {'files': files}
    )


def delete_file(request, pk):

    uploaded_file = get_object_or_404(
        UploadedFile,
        pk=pk
    )

    uploaded_file.file.delete()

    uploaded_file.delete()

    messages.success(
        request,
        "File deleted successfully!"
    )

    return redirect('file_list')