#!/bin/bash
# copies changed files of the working copy to the shared folder (no _pub)
cd /home/user/book && cp -ru $(ls -A | grep -v '^_pub$') /mnt/project-files/bephoahoc/book/
