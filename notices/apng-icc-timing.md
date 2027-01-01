# Fictional APNG with sRGB profile

The images are fictional derivatives of the repository's APNG fixture under the [MIT NON-AI license](../LICENSE). Their sRGB ICC profile is copied from the fictional field chart; see its [profile provenance](srgb-field-chart.md). The two files differ only in the second frame delay and its PNG checksum.

To regenerate the pair, run `python3 recipes/apng-icc-timing-pair.py /path/to/output-folder` with Pillow installed. The folder must exist and must not contain either output file.
