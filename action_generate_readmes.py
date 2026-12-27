"""Refresh bearing-holder guides from matching assembly views and rebuild navigation."""
import argparse
import catalogue


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("markdown_only", False)
    if not kwargs["markdown_only"]:
        import working_books
        working_books.main(filter=kwargs["filter"], reuse_views=True)
    catalogue.navigation()
    return catalogue.verify()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--markdown-only", action="store_true")
    main(**vars(parser.parse_args()))
    import working_showcase
    working_showcase.main()
