import re

import xbmc
import xbmcvfs

class SessionStatus:
    EMPTY = "empty"
    ACTIVE = "active"
    INACTIVE = "inactive"

class PinAction:
    RESET = 0
    INPUT = 1
    SKIP = 2

def strip_html(text):
    if not text:
        return ''
    return re.sub('<[^>]*?>', '', str(text))

def read_session_id_from_file(path):
    '''
    Reads a session id from a text file.
    The file may contain a bare session id or a full cookie string,
    e.g. "JSESSIONID=<session id>". Returns an empty string if there is no session id.
    '''
    session_id = ''
    try:
        with xbmcvfs.File(path, 'r') as f:
            content = f.read()
        for line in content.splitlines():
            if line.strip() != '':
                session_id = line.strip()
                break
    except Exception as e:
        xbmc.log("Kyivstar: error reading session file: " + str(e), xbmc.LOGERROR)
        return ''

    if '=' in session_id:
        name, _, value = session_id.partition('=')
        if name.strip().lower() == 'jsessionid':
            session_id = value
    return session_id.split(';', 1)[0].strip().strip('"\'')
