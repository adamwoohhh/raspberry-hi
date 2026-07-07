from respbery_pi.cli import main


def test_main_prints_greeting(capsys):
    main()

    captured = capsys.readouterr()
    assert captured.out == "Hello from RespberyPi!\n"
