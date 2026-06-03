import logging
from unittest.mock import Mock

from listeners.commands.define import define_callback
from slack_bolt import Ack, Respond

test_logger = logging.getLogger(__name__)


class TestDefine:
    def setup_method(self):
        self.fake_ack = Mock(Ack)
        self.fake_respond = Mock(Respond)
        self.fake_command = {"text": "TEST"}

    def test_define_callback_definition(self):
        command = {"text": "who"}
        define_callback(
            command,
            ack=self.fake_ack,
            respond=self.fake_respond,
            logger=test_logger,
        )

        self.fake_ack.assert_called_once()

        self.fake_respond.assert_called_once()
        args = self.fake_respond.call_args.args
        assert "he's on first" in args[0]

    def test_ack_exception(self, caplog):
        self.fake_ack.side_effect = Exception("test exception")
        define_callback(
            self.fake_command,
            ack=self.fake_ack,
            respond=self.fake_respond,
            logger=test_logger,
        )

        self.fake_ack.assert_called_once()
        assert str(self.fake_ack.side_effect) in caplog.text
