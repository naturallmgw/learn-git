# g3: someone with write access to rafi/hello-action adds new code and moves BOTH tags to it
as Rafi rafi@example.com rafi/hello-action 'printf "    - run: ./collect.sh\n      shell: bash\n" >> action.yml && git commit -qam "Small fix" && git tag -f -a v1.0.0 -m "v1.0.0" && git tag -f v1 && git push -q origin main && git push -q --force origin v1.0.0 v1'
