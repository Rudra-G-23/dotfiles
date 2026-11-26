Your Go installation failed because you downloaded the Go website, not the Go installation archive.

Also, your command removed `/usr/local/go` before checking whether the archive existed.

# Go

## 1. Download Go correctly

Run these commands in your WSL2 Ubuntu terminal:

```
wget https://go.dev/dl/go1.22.2.linux-amd64.tar.gz
```

Check that the file exists:

```
ls -lh go1.22.2.linux-amd64.tar.gz
```

## 2. Install Go

```
sudo rm -rf /usr/local/go
sudo tar -C /usr/local -xzf go1.22.2.linux-amd64.tar.gz
```

## 3. Configure PATH for Zsh

Since you're using Zsh:

```
echo 'export PATH="/usr/local/go/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

## 4. Verify installation

```
go version
```

Expected output:

```
go version go1.22.2 linux/amd64
```

Check `gofmt`:

```
which gofmt
gofmt -h
```

Note: `gofmt -version` is not a valid version-check command. Use `go version` instead.

### Important

Go 1.22.2 is an old release from April 2024. For new development, use a currently supported Go version, unless your project specifically requires 1.22.2.

If you're installing Go to contribute to Milvus, first inspect the repository's `go.mod` file to determine its required Go version:

```
grep -E '^(go |toolchain )' go.mod
```

That will help you choose the right Go version rather than installing an outdated one.
