#!/usr/bin/env python3
#
#============================================================================
#
# NAME
#
#     millerRabin.py
#
# DESCRIPTION
#
#     Miller-Rabin test for primality.
#
# USAGE
#
#     To test n for primality using random number a, 
#
#     python millerRabin.py n a 1
#
#  METHOD
#  
#       Miller-Rabin probabilistic primality test, described by 
# 
#           D. E. Knuth, THE ART OF COMPUTER PROGRAMMING, VOL. 2, 3rd ed.,
#           Addison-Wesley, 1998, pg. 395.
# 
#           Errata for Volume 2: http://www-cs-faculty.stanford.edu/~knuth/taocp.html
#  
#       Let
#                    k
#           n - 1 = 2  q
#  
#       for odd q.  Now suppose n is prime and
# 
#             q
#            x  mod n != 1
#  
#       Then the sequence of successive squarings,
# 
#                                             k-1            k
#                 q          2q              2   q          2  q
#          y = { x  mod n, x    mod n, ..., x      mod n,  x     mod n }
#  
#                                                          p-1
#       must end with 1 by Fermat's little theorem, since a    = 1 (mod p) for prime p, and so that
#  
#                k
#               2 q          n-1
#              x    mod n = x    mod n = 1
# 
#       The element in the sequence just before the 1 first appears must be n-1.  Let this element be called y.
# 
#                k-1
#               2    q
#           y =     
#  
#        then
#  
#            2
#           y = 1 (mod n)
#       
#       But in the field GF( n ), this polynomial equation
#  
#       has only two solutions, y = +1 or y = -1, i.e. y = n-1 mod n.  
# 
#       So if these conditions fail, n is definitely composite.  
# 
#       If the conditions succeed, we cannot tell for sure n is prime, but the probability the algorithm was 
#       fooled in this case is bounded above by about 1/4 for any n.
#  
# EXAMPLES
#
#     python3 millerRabin.py 104729 47340 1
#
#     Running Python Version 3.14.8
#     Testing n = 104729 for primality using random integer x = 47340
#     Remove powers of 2
#     k = 1 nm1 = 52364
#     k = 2 nm1 = 26182
#     k = 3 nm1 = 13091
#     k = 3 q = nm1 = 13091
#     Generate and test the sequence x^(q^k) mod n. 
#     j = 0 y = 87711
#     j = 1 y = 36639
#     j = 2 y = 104728
#     Probably prime.  Found y = n-1 or j = 0 and y = 1  y = 104728 j = 2
#     Probably prime
#
#
#     python3 millerRabin.py 9999613 32423 1  
#
#     Running Python Version 3.14.8
#     Testing n = 9999613 for primality using random integer x = 32423
#     Remove powers of 2
#     k = 1 nm1 = 4999806
#     k = 2 nm1 = 2499903
#     k = 2 q = nm1 = 2499903
#     Generate and test the sequence x^(q^k) mod n. 
#     j = 0 y = 1114647
#     j = 1 y = 6018585
#     j = 2 y = 7300437
#     Definitely composite.  Fell off the end of the loop.
#     Definitely composite
# 
# AUTHOR
#
#     Sean E. O'Connor        3 Apr 2015  Version 1.0 released.
#     Sean E. O'Connor       14 Dec 2026  Version 1.1 released.
#
# NOTES
#
#    Python interpreter:               https://www.python.org/
#    Python tutorial and reference:    http://docs.python.org/lib/lib.html
#    Python regular expression howto:  https://docs.python.org/3.7/howto/regex.html
#
# LEGAL
#
#     millerRabin.py Version 1.1 - A Python program to do the Miller-Rabin test for primality.
#     Copyright (C) 2017-2026 by Sean Erik O'Connor.  All Rights Reserved.
#
#     This program is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.
#
#     This program is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.
#
#     You should have received a copy of the GNU General Public License
#     along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
#     The author's address is seanerikoconnor!AT!gmail!DOT!com
#     with !DOT! replaced by . and the !AT! replaced by @
#
#============================================================================

import sys

def main():

    print( f"Running Python Version {sys.version_info[ 0 ]}.{sys.version_info[ 1 ]}.{sys.version_info[ 2 ]}" )

    if len( sys.argv ) != 4:
        print( "Usage: python MillerRabin.py n x d" )
        print( "    n   number to be tested for primality" )
        print( "    x   random integer in 1 < x < n-1" )
        print( "    d   nonzero turns on debug prints" )
        sys.exit()
    else:
        n = int( sys.argv[ 1 ] )
        x = int( sys.argv[ 2 ] )
        if int( sys.argv[ 3 ] ) == 0:
            debug = False
        else:
            debug = True

        if debug:
            print( f"Testing n = {n} for primality using random integer x = {x}" )

        try:
            if MillerRabin( n, x, debug ):
                print( "Probably prime" )
            else:
                print( "Definitely composite" )
        except ValueError as e:
            print( f"ERROR: {e}" )
            sys.exit( 1 )

        sys.exit( 0 )

def MillerRabin( n, x, debug ):
    # Check bounds on n.
    if n <= 0:
        raise ValueError( f"input out of range, must have n = {n} > 0" )

    # n = 1 is neither prime nor composite.
    if n == 1:
        raise ValueError( f"n = {n} is neither prime nor composite." )

    # But 2 is prime.
    if n == 2:
        return True

    # And so is 3.   3 would fail the range check for x below if we pass it on.  Thanks to Google Gemini for finding this bug.
    if n == 3:
        return True

    # Check is n is even.
    if n % 2 == 0:
        if debug:
            print( f"n = {n} is even" )
        return False

    # Now n > 1 is an odd integer.

    # Check the range of x is in (1, n-1)
    # Since q is odd, x = n-1 would cause failure of the Miller-Rabin test as follows:
    #   q             q             q
    #  x  mod n = (-1)  mod n = (-1) mod n = (-1) mod n = n-1
    # Thus any composite n would trigger the probably prime test erroneously when checking y = n-1
    # Thanks to Google Gemini for pointing out this error in Knuth which says 1 < x < n instead of 1 < x < n-1.
    if not ( (1 < x) and (x < n-1) ):
        raise ValueError( f"input out of range, x = {x} must be in 1 < {x} < {n-1}" )

    #                                                     k
    # Factor out powers of 2 to find odd q where n - 1 = 2  q and q is odd.
    nm1 = n - 1
    k = 0

    if debug:
        print( "Remove powers of 2" )

    while nm1 % 2 == 0:
        nm1 //= 2
        k += 1
        if debug:
            print( f"k = {k} nm1 = {nm1}" )

    q = nm1

    # Now
    #              k
    # q = (n-1) / 2 
    #
    if debug:
        print( f"k = {k} q = nm1 = {q}" )

    #       q
    #  y = x  (mod n)
    y = pow( x, q, n )

    if debug:
        print( "Generate and test the sequence x^(q^k) mod n" )

    for j in range (0,k+1):
        # Now
        #       j
        #      2 q
        # y = x    mod n
        if debug:
            print( f"j = {j} y = {y}" )

        # If j = 0 and y = 1 already, terminate as probably prime.
        if (j == 0 and y == 1):
            if debug:
                print( "Probably prime.  Found y = 1 when j = 0" )
            return True
        #          j
        #         2 q
        # If y = x    mod n = n-1, terminate as probably prime.  The next item in sequence will be 1 for sure.
        if y == n-1:
            if debug:
                print( f"Probably prime.  Found y = n-1 y = {y} when j = {j}" )
            return True
        # Test if j > 0 and y = 1.  We never found y = n-1 term or else we'd have exited out in the previous step.  Terminate as not prime.
        if j > 0 and y == 1:
            if debug:
                print( "Definitely composite.  Found y = 1 when j > 0" )
            return False

        y = pow( y, 2, n )

    # If we got here j = k and the sequence had no 1 or n-1 terms so n is composite.
    if debug:
        print( "Definitely composite.  Fell off the end of the loop." )
    return False

# Call the main.
if __name__ == '__main__':
    main()
