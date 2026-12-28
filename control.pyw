import sys

if __name__ == '__main__':
    if '--monitor' in sys.argv:
        from monitor import main
    else:
        from dashboard import main
    main()
