from datetime import datetime


def parse_and_inspect_date(date_str):
    """
    Parse ngày upload.
    Nếu lỗi trả về None.
    """

    try:
        return datetime.strptime(
            date_str,
            "%Y-%m-%d"
        )

    except ValueError:

        print(
            f"[WARNING] Ngày upload "
            f"'{date_str}' không hợp lệ."
        )

        return None