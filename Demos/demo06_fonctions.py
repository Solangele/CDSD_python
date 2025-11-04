#Fonction sans paramètre ni valeur de retour
def saluer () :
    #afficher un message de salutation
    print("Bonjour tout le monde !")
#appel de la fonction 
saluer() #va Bonjour tout le monde !


#fonction avec paramètres
def saluer_personne(nom) :
    print(f"Bonjour {nom} !")
#appeler la fonction avec argument
saluer_personne("Angèle") # va afficher Bonjour Angèle !


# Les retours de valeur
def addition(a , b) :
    # retourne la somme de deux nombres
    print(f"{a} + {b} = ")
    return a + b # attention dès qu'on met return, le programme s'arrête
res = addition(2,5)
print(res)


#paramètres avec valeurs par défaut
def bienvenue(nom="Invité") :
    #affiche un message de bienvenue avec le nom par défaut
    print(f"Bienvenue {nom} !")
bienvenue() #Bienvenue Invité !
bienvenue("Bob") #Bienvenue Bob !


#Fonction en précisant les types des arguments et de retour
def somme_nom(nom : str, nbr1 : float , nbr2 : int) -> float :
    print(f"Bonjour {nom}, je fais la somme de {nbr1} et {nbr2} et renvoi le résultat")
    return nbr1 + nbr2

result = somme_nom("Toto", 23.5, 65)
print(result)
#result2 = somme_nom(89,"Baba", 21.5) va retourner une erreur car les paramètres ne sont pas respectés, on met un str sur un float et on veut l'additionner, par contre on peut laisser 89 en premier paramètre, il sera mit en str

 
def greet(name : str) -> str : 
    """
    On peut mettre des explications sur la fonction
    cette fonction prend un nom en entrée et affiche un message de bienvenue
    on a typé le paramètre en str et spécifié que ça devrait être un str dans le return
    """
    return f"Bonjour {name}"
print(greet("Toto"))
print(greet.__doc__)

help('modules')
# __future__          _string             dis                 queue
# __hello__           _strptime           doctest             quopri
# __phello__          _struct             email               random
# _abc                _suggestions        encodings           re
# _aix_support        _symtable           ensurepip           reprlib
# _android_support    _sysconfig          enum                rlcompleter
# _apple_support      _testbuffer         errno               runpy
# _ast                _testcapi           faulthandler        sched
# _ast_unparse        _testclinic         filecmp             secrets
# _asyncio            _testclinic_limited fileinput           select
# _bisect             _testconsole        fnmatch             selectors
# _blake2             _testimportmultiple fractions           shelve
# _bz2                _testinternalcapi   ftplib              shlex
# _codecs             _testlimitedcapi    functools           shutil
# _codecs_cn          _testmultiphase     gc                  signal
# _codecs_hk          _testsinglephase    genericpath         site
# _codecs_iso2022     _thread             getopt              smtplib
# _codecs_jp          _threading_local    getpass             socket
# _codecs_kr          _tkinter            gettext             socketserver
# _codecs_tw          _tokenize           glob                sqlite3
# _collections        _tracemalloc        graphlib            sre_compile
# _collections_abc    _types              gzip                sre_constants
# _colorize           _typing             hashlib             sre_parse
# _compat_pickle      _uuid               heapq               ssl
# _contextvars        _warnings           hmac                stat
# _csv                _weakref            html                statistics
# _ctypes             _weakrefset         http                string
# _ctypes_test        _winapi             idlelib             stringprep
# _datetime           _wmi                imaplib             struct
# _decimal            _zoneinfo           importlib           subprocess
# _elementtree        _zstd               inspect             symtable
# _functools          abc                 io                  sys
# _hashlib            annotationlib       ipaddress           sysconfig
# _heapq              antigravity         itertools           tabnanny
# _hmac               argparse            json                tarfile
# _imp                array               keyword             tempfile
# _interpchannels     ast                 linecache           test
# _interpqueues       asyncio             locale              textwrap
# _interpreters       atexit              logging             this
# _io                 base64              lzma                threading
# _ios_support        bdb                 mailbox             time
# _json               binascii            marshal             timeit
# _locale             bisect              math                tkinter
# _lsprof             builtins            mimetypes           token
# _lzma               bz2                 mmap                tokenize
# _markupbase         cProfile            modulefinder        tomllib
# _md5                calendar            msvcrt              trace
# _multibytecodec     cmath               multiprocessing     traceback
# _multiprocessing    cmd                 netrc               tracemalloc
# _opcode             code                nt                  tty
# _opcode_metadata    codecs              ntpath              turtle
# _operator           codeop              nturl2path          turtledemo
# _osx_support        collections         numbers             types
# _overlapped         colorsys            opcode              typing
# _pickle             compileall          operator            unicodedata
# _py_abc             compression         optparse            unittest
# _py_warnings        concurrent          os                  urllib
# _pydatetime         configparser        pathlib             uuid
# _pydecimal          contextlib          pdb                 venv
# _pyio               contextvars         pickle              warnings
# _pylong             copy                pickletools         wave
# _pyrepl             copyreg             pip                 weakref
# _queue              csv                 pkgutil             webbrowser
# _random             ctypes              platform            winreg
# _remote_debugging   curses              plistlib            winsound
# _sha1               dataclasses         poplib              wsgiref
# _sha2               datetime            posixpath           xml
# _sha3               dbm                 pprint              xmlrpc
# _signal             decimal             profile             xxsubtype
# _sitebuiltins       demo01_variables    pstats              zipapp
# _socket             demo02_manip_string pty                 zipfile
# _sqlite3            demo03_operateurs   py_compile          zipimport
# _sre                demo04_conditions   pyclbr              zlib
# _ssl                demo05_iterations   pydoc               zoneinfo
# _stat               demo06_fonctions    pydoc_data
# _statistics         difflib             pyexpat


