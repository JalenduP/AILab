def water_jug():
    jug4 = 0
    jug3 = 0

    print("Initial State")
    print("4L =", jug4, "3L =", jug3)

    # Fill 3L
    jug3 = 3
    print("Fill 3L:", jug4, jug3)

    # Pour into 4L
    transfer = min(jug3, 4 - jug4)
    jug4 += transfer
    jug3 -= transfer
    print("Pour 3L -> 4L:", jug4, jug3)

    # Fill 3L again
    jug3 = 3
    print("Fill 3L:", jug4, jug3)

    # Pour again
    transfer = min(jug3, 4 - jug4)
    jug4 += transfer
    jug3 -= transfer
    print("Pour 3L -> 4L:", jug4, jug3)

    # Empty 4L
    jug4 = 0
    print("Empty 4L:", jug4, jug3)

    # Pour remaining water
    jug4 = jug3
    jug3 = 0
    print("Pour remaining to 4L:", jug4, jug3)

    print("\nExactly 2 litres obtained in 4L jug.")

water_jug()