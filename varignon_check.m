% Symbolically verify Varignon's vector identity.
% Requires MATLAB with Symbolic Math Toolbox.

syms ax ay bx by cx cy dx dy real

A = [ax; ay];
B = [bx; by];
C = [cx; cy];
D = [dx; dy];

% Function handle: computes the midpoint of two 2D column vectors.
mid = @(P, Q) (P + Q) / 2;

E = mid(A, B);
F = mid(B, C);
G = mid(C, D);
H = mid(D, A);

% The difference must be the zero vector.
residual = simplify((F - E) - (G - H));

assert(isAlways(residual(1) == 0), ...
    'The first coordinate identity was not established.');
assert(isAlways(residual(2) == 0), ...
    'The second coordinate identity was not established.');

disp("MATLAB: Varignon's vector identity verified symbolically.");
