# g3: Rafi publishes a small action, rafi/hello-action, with a release tag v1.0.0 and a moving major tag v1
ghrepo rafi/hello-action
as Rafi rafi@example.com rafi/hello-action 'printf "name: Hello\ndescription: Say hello\nruns:\n  using: composite\n  steps:\n    - run: echo Hello\n      shell: bash\n" > action.yml && git add action.yml && git commit -qm "First version of hello-action" && git tag -a v1.0.0 -m "v1.0.0" && git tag v1 && git push -q origin main v1.0.0 v1'
