# -*-coding: utf-8 -*-
"""
Created on Mon Jan 01 13:53:33 2024

@author: Martín Araya
"""
from __future__ import annotations
from typing import Tuple, Optional
from os.path import isfile, isdir

__all__ = ['extension', 'Filepath', 'get_folder', 'get_file', 'get_name', 'get_extension']


class Filepath(object):
    """
    Object-oriented interface for file path parsing.
    
    Parses a file path and provides convenient access to path components:
    folder, filename, extension, and full path.
    
    Attributes:
        folder (str): Path to the folder containing the file
        name (str): Filename without extension
        extension (str): File extension (includes dot, e.g., '.txt')
        file_path (str): Complete file path (normalized)
    
    Examples:
        >>> fp = Filepath('path/to/document.pdf')
        >>> fp.name
        'document'
        >>> fp.extension
        '.pdf'
        >>> fp.folder
        'path/to/'
    """
    __slots__ = ['folder', 'name', 'extension', 'file_path']
    
    def __init__(self, file_path: str):
        """Initialize Filepath with a file path string.
        
        Parses the file path and extracts folder, name, and extension components.
        
        :param file_path: Path to file (absolute or relative)
        :type file_path: str
        :return: None
        :rtype: None
        """
        _temp = extension(file_path)
        self.file_path = _temp[3]
        self.folder = _temp[2]
        self.name = _temp[1]
        self.extension = _temp[0]

    def get_folder(self) -> str:
        """Get the folder path.
        
        :return: Folder path
        :rtype: str
        """
        return self.folder

    def get_file(self) -> str:
        """Get the filename with extension.
        
        :return: Filename including extension
        :rtype: str
        """
        return f'{self.name}{self.extension}'

    def get_name(self) -> str:
        """Get the filename without extension.
        
        :return: Filename without extension
        :rtype: str
        """
        return self.name

    def get_extension(self) -> str:
        """Get the file extension.
        
        :return: File extension (includes dot, e.g., '.txt')
        :rtype: str
        """
        return self.extension

    @property
    def ext(self) -> str:
        """Get the file extension (property alias).
        
        :return: File extension (includes dot)
        :rtype: str
        """
        return self.extension


def extension(file_path: str, backslash_to_slash: bool = True, back_compatibility: bool = False) -> Tuple[str, str, str, str]:
    """
    Parse a file path into extension, name, folder, and full path.
    
    :param file_path: Path to file (absolute or relative)
    :type file_path: str
    :param backslash_to_slash: Convert backslashes to forward slashes
    :type backslash_to_slash: bool
    :param back_compatibility: Return tuple in different order for backward compatibility
    :type back_compatibility: bool
    :return: Tuple of (extension, name, folder, fullpath) when back_compatibility=False
    :rtype: tuple[str, str, str, str]
    
    Examples:
        >>> extension('path/to/file.txt')
        ('.txt', 'file', 'path/to/', 'path/to/file.txt')
        >>> extension('document.pdf')
        ('.pdf', 'document', '', 'document.pdf')
    """

    file_path = file_path.strip()

    if bool(backslash_to_slash) is True:
        file_path = file_path.replace('\\', '/')

    if file_path == '':
        if back_compatibility:
            return '', '', '', ''
        return '', '', '', ''

    is_directory = file_path.endswith('/')

    if '/' in file_path:
        last_slash = file_path.rfind('/')
        path_ = file_path[:last_slash + 1]
        base_name = file_path[last_slash + 1:]
    else:
        path_ = ''
        base_name = file_path

    if is_directory:
        folder = file_path if file_path.endswith('/') else file_path + '/'
        if back_compatibility:
            return '', '', folder, file_path
        return '', '', folder, file_path

    # Handle hidden files and multi-dot names
    if base_name.startswith('.') and base_name.count('.') == 1:
        name_ = base_name
        extension_ = ''
    elif '.' in base_name:
        last_dot = base_name.rfind('.')
        name_ = base_name[:last_dot]
        extension_ = base_name[last_dot:]
    else:
        name_ = base_name
        extension_ = ''

    fullpath_ = f"{path_}{name_}{extension_}"

    if back_compatibility:
        return name_, extension_, path_, fullpath_
    return extension_, name_, path_, fullpath_


def get_folder(file_path: str) -> str:
    """
    Extract the folder path from a file path.
    
    :param file_path: Path to file
    :type file_path: str
    :return: Folder path (empty string if file has no path)
    :rtype: str
    
    Examples:
        >>> get_folder('path/to/file.txt')
        'path/to/'
        >>> get_folder('file.txt')
        ''
    """
    return extension(file_path)[2]

def get_file(file_path: str) -> str:
    """
    Extract the filename (with extension) from a file path.
    
    :param file_path: Path to file
    :type file_path: str
    :return: Filename with extension
    :rtype: str
    
    Examples:
        >>> get_file('path/to/file.txt')
        'file.txt'
    """
    full_path = extension(file_path)
    return f'{full_path[1]}{full_path[0]}'

def get_extension(file_path: str) -> str:
    """
    Extract the file extension from a file path.
    
    :param file_path: Path to file
    :type file_path: str
    :return: File extension (includes the dot, e.g., '.txt')
    :rtype: str
    
    Examples:
        >>> get_extension('file.txt')
        '.txt'
        >>> get_extension('path/to/document.pdf')
        '.pdf'
    """
    return extension(file_path)[0]

def get_name(file_path: str) -> str:
    """
    Extract the filename (without extension) from a file path.
    
    :param file_path: Path to file
    :type file_path: str
    :return: Filename without extension
    :rtype: str
    
    Examples:
        >>> get_name('path/to/file.txt')
        'file'
        >>> get_name('document.pdf')
        'document'
    """
    return extension(file_path)[1]
