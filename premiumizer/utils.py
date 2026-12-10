import logging
import os
import sys
import time

runningdir = os.path.split(os.path.abspath(os.path.realpath(sys.argv[0])))[0]
rootdir = os.path.dirname(runningdir)
ConfDir = os.path.join(rootdir, 'conf')
LogsDir = os.path.join(ConfDir, 'logs')

# logging
log_format = '%(asctime)-20s %(name)-41s: %(levelname)-8s : %(message)s'
logging.basicConfig(filename=os.path.join(LogsDir, 'update.log'), level=logging.DEBUG, format=log_format,
                    datefmt='%m-%d %H:%M:%S')
logging.debug('runningdir = %s', runningdir)


def uncaught_exception(exc_type, exc_value, exc_traceback):
    if issubclass(exc_type, (SystemExit, KeyboardInterrupt)):
        return
    logging.error("Uncaught exception", exc_info=(exc_type, exc_value, exc_traceback))
    pass


sys.excepthook = uncaught_exception


def restart():
    logging.debug('def restart')
    time.sleep(4)
    exec(compile(open(os.path.join(runningdir, 'premiumizer.py'), "rb").read(),
                 os.path.join(runningdir, 'premiumizer.py'), 'exec'), globals(), globals())


if len(sys.argv) == 3:
    option_arg = sys.argv[1]
    os_arg = sys.argv[2]
    if not os_arg == '--windows':
        os_arg = ''
    if option_arg == '--restart':
        restart()
else:
    sys.exit()
