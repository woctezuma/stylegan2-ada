# Copyright (c) 2020, NVIDIA CORPORATION.  All rights reserved.
#
# NVIDIA CORPORATION and its licensors retain all intellectual property
# and proprietary rights in and to this software, related documentation
# and any modifications thereto.  Any use, reproduction, disclosure or
# distribution of this software and related documentation without an express
# license agreement from NVIDIA CORPORATION is strictly prohibited.

ARG BASE_IMAGE=nvcr.io/nvidia/tensorflow:20.10-tf1-py3@sha256:9206ed88af83ca5dd4ba6bd95cf6aff6f8432ce98699aa43c216222747dc4500
FROM $BASE_IMAGE

COPY requirements.txt /tmp/stylegan2-ada-requirements.txt
RUN python3 -m pip install --disable-pip-version-check --no-cache-dir \
    --requirement /tmp/stylegan2-ada-requirements.txt \
    && rm /tmp/stylegan2-ada-requirements.txt
