$env:MURZILKA_DB_USER = "postgres"
$env:MURZILKA_DB_PASSWORD = "your_password"
$env:MURZILKA_DB_NAME = "murzilka"
$env:MURZILKA_DB_HOST = "127.0.0.1"
$env:MURZILKA_DB_PORT = "5432"

[Environment]::SetEnvironmentVariable("MURZILKA_DB_USER", $env:MURZILKA_DB_USER, "User")
[Environment]::SetEnvironmentVariable("MURZILKA_DB_PASSWORD", $env:MURZILKA_DB_PASSWORD, "User")
[Environment]::SetEnvironmentVariable("MURZILKA_DB_NAME", $env:MURZILKA_DB_NAME, "User")
[Environment]::SetEnvironmentVariable("MURZILKA_DB_HOST", $env:MURZILKA_DB_HOST, "User")
[Environment]::SetEnvironmentVariable("MURZILKA_DB_PORT", $env:MURZILKA_DB_PORT, "User")