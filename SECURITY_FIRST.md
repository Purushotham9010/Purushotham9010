# Security action required before promoting the profile

The public `my-nginx-app` repository currently includes files named `yes` and `yes.pub`; `yes` contains an OpenSSH private key. Treat that key as compromised.

## Immediate order of operations

1. Remove the matching public key from every VM, server, Git provider, CI/CD agent, deploy-key list and `authorized_keys` file where it may be trusted.
2. Generate and use a new SSH key if access is still required.
3. Delete `yes` and `yes.pub` from the current branch.
4. Review the repository's **Security and quality → Secret scanning** alerts.
5. Consider cleaning the files from Git history after the key is revoked.
6. Enable push protection for your personal GitHub account.

## Remove the files from the latest branch

```bash
git clone https://github.com/Purushotham9010/my-nginx-app.git
cd my-nginx-app
git rm yes yes.pub
printf "yes\nyes.pub\n*.pem\n*.key\n.env\n" >> .gitignore
git add .gitignore
git commit -m "security: remove exposed SSH key files"
git push origin main
```

Deleting the files does not make the old key safe. Revocation or rotation is the critical step.

## Optional history cleanup

Only do this after revocation and after understanding that history rewriting changes commit hashes.

```bash
python -m pip install git-filter-repo
git filter-repo --sensitive-data-removal --path yes --path yes.pub --invert-paths
git push --force --all origin
git push --force --tags origin
```
