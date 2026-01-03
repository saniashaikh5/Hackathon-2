import logging
import json


class StructuredLogger(logging.Logger):
    def _log(
        self, level, msg, args, exc_info=None, extra=None, stack_info=False
    ):
        log_entry = {
            "timestamp": self.manager.converter(
                self.manager.timegen()
            ).isoformat(),
            "level": logging.getLevelName(level),
            "message": msg % args,
        }
        if extra:
            log_entry.update(extra)
        if exc_info:
            log_entry["exc_info"] = self.formatException(exc_info)

        super()._log(
            level, json.dumps(log_entry), None, exc_info, extra, stack_info
        )


logging.setLoggerClass(StructuredLogger)


def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Check if handlers already exist to prevent duplicate logs
    if not logger.handlers:
        handler = logging.StreamHandler()
        # Formatter expects JSON from _log
        formatter = logging.Formatter("%(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
