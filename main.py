from password_cracker import crack_sha1

if __name__ == "__main__":
    samples = [
        ("b305921a3723cd5d70a375cd21a61e60aabb84ec", False),
        ("c7ab388a5ebefbf4d550652f1eb4d833e5316e3e", False),
        ("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8", False),
        ("53d8b3dc9d39f0184144674e310185e41a87ffd5", True),
        ("da5a4e8cf89539e66097acd2f8af128acae2f8ae", True),
        ("ea3f62d498e3b98557f9f9cd0d905028b3b019e1", True)
    ]

    for h, use_salts in samples:
        result = crack_sha1(h, use_salts=use_salts)
        print(f"hash: {h}  use_salts={use_salts}  ->  {result}")
