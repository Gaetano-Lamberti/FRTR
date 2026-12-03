% Example 4.15 - reversible A + B = R + S, KC = 4
t  = [0 2 4 6 8 10 13 16 20 25 30]';
CA = [12.03 11.01 10.08 9.34 8.75 8.21 7.52 6.82 6.30 5.77 5.44]';
C0 = 12.03;  KC = 4;
x  = C0 - CA;                               % xi/V = CR
xe = C0*sqrt(KC)/(1 + sqrt(KC));            % xi_e/V
G  = xe/(2*C0*(C0 - xe))*log((xe - (2*xe/C0 - 1)*x)./(xe - x));
kf = (t'*G)/(t'*t);                         % Eq. (4.37)
fprintf('integral: kf = %.3g, kb = %.3g\n', kf, kf/KC)
r = -cdiff(t, CA);  A = CA(2:end-1);  R = x(2:end-1);
k = [A.^2, -R.^2] \ r;                      % kf, kb free
z = A.^2 - R.^2/KC;                         % KC known
fprintf('differential: kf = %.3g, kb = %.2g; kf(KC) = %.3g\n', ...
        k(1), k(2), (z'*r)/(z'*z))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
