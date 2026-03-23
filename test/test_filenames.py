"""Comprehensive tests for the filenames module."""

import pytest
from stringthings import extension, Filepath, get_folder, get_file, get_name, get_extension


class TestExtension:
    """Test the extension function."""

    def test_simple_filename(self):
        """Test simple filename with extension."""
        ext, name, folder, fullpath = extension('file.txt')
        assert ext == '.txt'
        assert name == 'file'
        assert folder == ''
        assert fullpath == 'file.txt'

    def test_no_extension(self):
        """Test filename without extension."""
        ext, name, folder, fullpath = extension('README')
        assert ext == ''
        assert name == 'README'
        assert folder == ''
        assert fullpath == 'README'

    def test_with_path(self):
        """Test file with folder path."""
        ext, name, folder, fullpath = extension('path/to/file.txt')
        assert ext == '.txt'
        assert name == 'file'
        assert folder == 'path/to/'
        assert fullpath == 'path/to/file.txt'

    def test_hidden_file(self):
        """Test hidden files (starting with dot)."""
        ext, name, folder, fullpath = extension('.gitignore')
        # .gitignore has no traditional extension
        assert ext == ''
        assert name == '.gitignore'

    def test_multiple_dots(self):
        """Test files with multiple dots."""
        ext, name, folder, fullpath = extension('archive.tar.gz')
        # Takes last dot as extension separator
        assert ext == '.gz'
        assert name == 'archive.tar'

    def test_windows_paths(self):
        """Test Windows-style paths."""
        ext, name, folder, fullpath = extension('C:\\Users\\file.txt')
        # Should convert backslashes to forward slashes (default)
        assert ext == '.txt'
        assert name == 'file'

    def test_trailing_slash(self):
        """Test path with trailing slash (directory path)."""
        ext, name, folder, fullpath = extension('C:\\Users\\', backslash_to_slash=True)
        # When path ends with slash, treat as directory
        assert folder.endswith('/')

    def test_strip_whitespace(self):
        """Test that paths are stripped of whitespace."""
        ext, name, folder, fullpath = extension('  file.txt  ')
        assert name == 'file'
        assert fullpath == 'file.txt'

    def test_various_extensions(self):
        """Test various file extensions."""
        for filename, expected_ext in [
            ('document.pdf', '.pdf'),
            ('image.png', '.png'),
            ('archive.zip', '.zip'),
            ('script.py', '.py'),
            ('data.json', '.json'),
        ]:
            ext, _, _, _ = extension(filename)
            assert ext == expected_ext

    def test_back_compatibility_mode(self):
        """Test back_compatibility parameter."""
        # When back_compatibility=True, order is different
        result = extension('path/to/file.txt', back_compatibility=True)
        name, ext, folder, fullpath = result
        assert name == 'file'
        assert ext == '.txt'
        assert folder == 'path/to/'


class TestGetFilename:
    """Test helper functions."""

    def test_get_extension(self):
        """Test get_extension function."""
        assert get_extension('file.txt') == '.txt'
        assert get_extension('README') == ''
        assert get_extension('path/to/document.pdf') == '.pdf'

    def test_get_name(self):
        """Test get_name function."""
        assert get_name('file.txt') == 'file'
        assert get_name('path/to/file.txt') == 'file'
        assert get_name('README') == 'README'

    def test_get_folder(self):
        """Test get_folder function."""
        assert get_folder('file.txt') == ''
        assert get_folder('path/to/file.txt') == 'path/to/'
        assert get_folder('/absolute/path/file.txt') == '/absolute/path/'

    def test_get_file(self):
        """Test get_file function (returns name+extension)."""
        assert get_file('file.txt') == 'file.txt'
        assert get_file('path/to/document.pdf') == 'document.pdf'
        assert get_file('README') == 'README'


class TestFilepath:
    """Test the Filepath class."""

    def test_initialization(self):
        """Test Filepath object initialization."""
        fp = Filepath('path/to/file.txt')
        assert fp.name == 'file'
        assert fp.extension == '.txt'
        assert fp.folder == 'path/to/'
        assert fp.file_path == 'path/to/file.txt'

    def test_get_methods(self):
        """Test Filepath getter methods."""
        fp = Filepath('documents/report.pdf')
        assert fp.get_name() == 'report'
        assert fp.get_extension() == '.pdf'
        assert fp.get_folder() == 'documents/'
        assert fp.get_file() == 'report.pdf'

    def test_ext_property(self):
        """Test the ext property."""
        fp = Filepath('data.json')
        assert fp.ext == '.json'

    def test_simple_filename(self):
        """Test Filepath with simple filename."""
        fp = Filepath('file.txt')
        assert fp.name == 'file'
        assert fp.extension == '.txt'
        assert fp.folder == ''

    def test_no_extension(self):
        """Test Filepath with file without extension."""
        fp = Filepath('Makefile')
        assert fp.name == 'Makefile'
        assert fp.extension == ''
        assert fp.folder == ''

    def test_windows_path(self):
        """Test Filepath with Windows paths."""
        fp = Filepath('C:\\Users\\Documents\\file.txt')
        assert fp.name == 'file'
        assert fp.extension == '.txt'

    def test_absolute_path(self):
        """Test Filepath with absolute path."""
        fp = Filepath('/home/user/documents/file.txt')
        assert fp.name == 'file'
        assert fp.extension == '.txt'
        assert fp.folder == '/home/user/documents/'

    def test_hidden_file(self):
        """Test Filepath with hidden file."""
        fp = Filepath('/home/user/.bashrc')
        assert fp.extension == ''
        assert fp.name == '.bashrc'

    def test_multiple_dots(self):
        """Test Filepath with filename containing multiple dots."""
        fp = Filepath('backup.2024.01.15.tar.gz')
        assert fp.extension == '.gz'
        assert fp.name == 'backup.2024.01.15.tar'

    def test_trailing_slash_handling(self):
        """Test Filepath with trailing slash (directory)."""
        fp = Filepath('path/to/directory/')
        # When path ends with /, folder path should be adjusted
        assert '/' in fp.folder or fp.folder.endswith('/')
