from .grow import grow
from .sortify import sortify
from ..objects.lilyblock import block


class ColumnBuilder:
    def __init__(
        self, column_count=0, total_width=80, justify="left", spacing=3
    ):
        self.column_count = column_count
        self.total_width = total_width
        self.justify = justify
        self.spacing = spacing

    def make_columns(self, iterable, sort=True, horizontal=False):
        iterable = [grow(item) for item in iterable]
        column_count = self._get_column_count
        entries_per_column, remainder = divmod(len(iterable), column_count)
        if remainder > 0:
            entries_per_column += 1

        if sort:
            iterable = sortify(iter)

        column_size = self.total_width // column_count
        item_size = column_size - self.spacing
        iterable = self._resize_all(iterable, item_size, self.justify)

        if horizontal:
            rows = self._make_rows_horizontally(
                iterable, column_count, entries_per_column
            )
        else:
            rows = self._make_rows_vertically(
                iterable, column_count, entries_per_column
            )

        return self._merge_rows_to_lilyblock(rows)

    def _make_rows_horizontally(
        self, iterable, column_count, entries_per_column
    ):
        rows = []
        for i in range(entries_per_column):
            start = column_count * i
            stop = start + column_count
            rows.append(iterable[start:stop])
        return rows

    def _make_rows_vertically(
        self, iterable, column_count, entries_per_column
    ):
        rows = []
        for i in range(entries_per_column):
            rows.append(iterable[i::entries_per_column])
        return rows

    def _get_column_count(self, iterable):
        if self.column_count != 0:
            return self.column_count

        longest_item_size = max([len(item) for item in iterable])
        columns = self.total_width // (longest_item_size + self.spacing)

        # If we have fewer items than columns, we aren't going to
        # fill all of the columns.
        if len(iterable) < columns:
            columns = len(iterable)
        if columns == 0:
            return 1
        return columns

    def _resize_all(self, iterable, item_size, justify):
        return [
            s.resize(item_size, justify, add_elipsis=True, fillchar=" ")
            for s in iter
        ]

    def _merge_rows_to_lilyblock(self, rows):
        space = grow(" " * self.spacing)
        rows = [space.join(row) for row in rows]
        return block(rows)


def columnify(
    iterable,
    columns=0,
    width=80,
    justify="left",
    sort=True,
    spacing=3,
    horizontal=False,
):
    builder = ColumnBuilder(
        column_count=columns,
        total_width=width,
        justify=justify,
        spacing=spacing,
    )
    return builder.make_columns(iterable, sort=sort, horizontal=horizontal)
